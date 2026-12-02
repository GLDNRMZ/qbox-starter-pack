"""Generate recipe.yaml from pack.json + pack.lock.json.

Every download goes through codeload.github.com or GitHub release assets, never api.github.com:
txAdmin's download_github action uses the API zipball endpoint, which is limited to 60 requests
per hour per IP. A pack this size would hit that limit part-way through the install.

Usage: python tools/gen_recipe.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, load_pack, load_lock, source_for, repo_name  # noqa: E402
from install_edits import INSTALL_EDITS  # noqa: E402

OVERRIDES = os.path.join(ROOT, 'overrides')
DOCS_RES = os.path.join(ROOT, 'docs', 'resources')


# (JavaScript regex, literal replacement) pairs for SQL written for the mysql CLI; see `sqlFix` in pack.json
SQL_FIXES = [
    (r'END\s*//\s*\r?\n\s*DELIMITER\s*;', 'END;'),
    (r'DELIMITER\s*//\s*\r?\n', ''),
    (r'NO_AUTO_CREATE_USER,?', ''),
]


def q(s):
    """Quote a scalar for YAML. JSON strings are valid YAML double-quoted scalars."""
    return json.dumps(s, ensure_ascii=False)


class Recipe:
    def __init__(self):
        self.lines = []

    def comment(self, text):
        self.lines.append('')
        self.lines.append(f'  # {text}')

    def task(self, action, **opts):
        self.lines.append(f'  - action: {action}')
        for k, v in opts.items():
            if isinstance(v, bool):
                self.lines.append(f'    {k}: {"true" if v else "false"}')
            elif isinstance(v, (int, float)):
                self.lines.append(f'    {k}: {v}')
            else:
                self.lines.append(f'    {k}: {q(v)}')


def tag_archive_folder(repo, tag):
    # GitHub names tag archives "<repo>-<tag without a leading v>"
    return f"{repo_name(repo)}-{tag[1:] if tag[:1] in 'vV' and tag[1:2].isdigit() else tag}"


def main():
    pack, lock = load_pack(), load_lock()
    r = Recipe()

    # ---- base files: Qbox's own recipe repo (items.lua, qbox.sql, cfg files) ----
    base_sha = lock['__base__']['commit']
    base_repo = pack['base']['repo']
    r.comment(f'Qbox base files ({base_repo} @ {base_sha[:10]})')
    r.task('download_file', url=f'https://codeload.github.com/{base_repo}/zip/{base_sha}', path='./tmp/dl/qbox-base.zip')
    r.task('unzip', src='./tmp/dl/qbox-base.zip', dest='./tmp/x/qbox-base')
    r.task('move_path', src=f'./tmp/x/qbox-base/{repo_name(base_repo)}-{base_sha}', dest='./tmp/qbox')

    # ---- this pack's own files: configs, docs, server cfgs, sql ----
    pr, pt = pack['packRepo'], pack['packTag']
    r.comment(f'Starter pack files ({pr} @ {pt})')
    r.task('download_file', url=f'https://codeload.github.com/{pr}/zip/refs/tags/{pt}', path='./tmp/dl/pack.zip')
    r.task('unzip', src='./tmp/dl/pack.zip', dest='./tmp/x/pack')
    r.task('move_path', src=f'./tmp/x/pack/{tag_archive_folder(pr, pt)}', dest='./tmp/pack')

    for f in ('server.cfg', 'permissions.cfg', 'ox.cfg', 'voice.cfg', 'misc.cfg', 'pack.cfg'):
        r.task('move_path', src=f'./tmp/pack/server/{f}', dest=f'./{f}', overwrite=True)
    r.task('move_path', src='./tmp/pack/server/myLogo.png', dest='./myLogo.png', overwrite=True)

    r.comment('Database')
    r.task('connect_database')
    r.task('query_database', file='./tmp/qbox/qbox.sql')

    # ---- resources ----
    current_folder = None
    for i, res in enumerate(pack['resources']):
        rid, folder = res['id'], res['folder']
        if folder != current_folder:
            r.comment(f'{folder}')
            current_folder = folder
        src = source_for(res, lock[rid])
        dl = f'./tmp/dl/{rid}.zip'
        x = f'./tmp/x/{rid}'
        r.task('download_file', url=src['url'], path=dl)
        r.task('unzip', src=dl, dest=x)
        dest_folder = f'./resources/{folder}'
        if res.get('iconPack'):
            # Not a resource: an image set. It stays in ./tmp and only fills gaps (see below).
            continue
        if src['kind'] == 'commit':
            inner = f"{x}/{src['top']}"
            if res.get('subpath'):
                inner += '/' + res['subpath']
            if res.get('dest'):
                target = f"./resources/{res['dest']}"
            elif res.get('flatten'):
                target = dest_folder
            else:
                target = f'{dest_folder}/{rid}'
            if res.get('merge'):
                # copy INTO an existing folder (e.g. extra images into ox_inventory's own images) instead of
                # replacing it, so files the target already ships are kept
                r.task('copy_path', src=inner, dest=target, overwrite=True)
            else:
                r.task('move_path', src=inner, dest=target, overwrite=True)
        else:
            dirs = lock[rid]['release'].get('dirs') or [rid]
            for d in dirs:
                if d == '':
                    r.task('move_path', src=x, dest=f'{dest_folder}/{rid}', overwrite=True)
                else:
                    r.task('move_path', src=f'{x}/{d}', dest=f'{dest_folder}/{d}', overwrite=True)
        for sql in res.get('sql', []):
            sql_file = f'{dest_folder}/{rid}/{sql}'
            if res.get('sqlFix'):
                # The file is written for the mysql command-line client: `DELIMITER //` blocks around triggers.
                # txAdmin sends files straight to the server, which rejects DELIMITER. The server accepts a
                # trigger's BEGIN...END body as a normal statement, so drop DELIMITER and end with `;`.
                # NO_AUTO_CREATE_USER is also removed: MySQL 8 no longer accepts it.
                # `"sqlFix": true` applies those fixes; a list of [search, replace] pairs applies just those
                # (for example making a creator's `DROP TABLE` + `CREATE TABLE` safe to run on a live database).
                fixes = res['sqlFix'] if isinstance(res['sqlFix'], list) else SQL_FIXES
                for search, replace in fixes:
                    r.task('replace_string', mode='literal', file=sql_file, search=search, replace=replace)
            r.task('query_database', file=sql_file)
        for p in res.get('remove', []):
            r.task('remove_path', path=f'{dest_folder}/{rid}/{p}' if not res.get('flatten') else f'{dest_folder}/{p}')
        if res.get('installEdits'):
            # Edits made on the server owner's machine during install, for resources whose license does not
            # allow the pack to host a modified copy of their files (see tools/install_edits.py).
            for rel, search, replace in INSTALL_EDITS[res['installEdits']]:
                r.task('replace_string', mode='literal', file=f'{dest_folder}/{rid}/{rel}', search=search, replace=replace)

    # ---- pack overlays: pre-tuned configs, items, jobs ----
    r.comment('Item images: each creator ships icons for their items; Qbox images are kept when names clash')
    for res in pack['resources']:
        imgs = res.get('images') or []
        for img_dir in ([imgs] if isinstance(imgs, str) else imgs):
            r.task('copy_path', src=f"./resources/{res['folder']}/{res['id']}/{img_dir}",
                   dest='./resources/[ox]/ox_inventory/web/images', overwrite=False)

    # Icon packs only fill items that still have no picture: existing images are never replaced, so
    # Qbox's and each creator's own icons win. `aliases` gives an item without a same-named icon a close match.
    for res in pack['resources']:
        if not res.get('iconPack'):
            continue
        src = source_for(res, lock[res['id']])
        icon_dir = f"./tmp/x/{res['id']}/{src['top']}/{res['subpath']}"
        r.comment(f"Icons from {res['repo']} for items that have none")
        r.task('copy_path', src=icon_dir, dest='./resources/[ox]/ox_inventory/web/images', overwrite=False)
        for item, icon in res.get('aliases', {}).items():
            r.task('copy_path', src=f'{icon_dir}/{icon}.png',
                   dest=f'./resources/[ox]/ox_inventory/web/images/{item}.png', overwrite=False)

    r.comment('Pack configuration (pre-tuned config files, items, jobs, images)')
    r.task('copy_path', src='./tmp/pack/overrides/resources', dest='./resources', overwrite=True)
    r.task('move_path', src='./tmp/pack/pack-resources', dest='./resources/[pack]', overwrite=True)
    r.task('query_database', file='./tmp/pack/sql/pack.sql')

    # ---- docs ----
    r.comment('Documentation: one PACK_README.md next to each resource, plus the guides in ./docs')
    for res in pack['resources']:
        if res.get('docs') is False:
            continue
        rid = res['id']
        src = source_for(res, lock[rid])
        dirs = (lock[rid]['release'].get('dirs') if src['kind'] == 'release' else None) or [rid]
        main_dir = rid if rid in dirs or '' in dirs else dirs[-1]
        r.task('copy_path', src=f'./tmp/pack/docs/resources/{rid}.md',
               dest=f"./resources/{res['folder']}/{main_dir}/PACK_README.md", overwrite=True)
    r.task('move_path', src='./tmp/pack/docs', dest='./docs', overwrite=True)

    r.comment('Clean up')
    r.task('remove_path', path='./tmp')

    header = [
        '# Generated by tools/gen_recipe.py from pack.json and pack.lock.json. Do not edit by hand.',
        '$engine: 3',
        '$onesync: on',
        f'name: {q(pack["name"])}',
        f'version: {q(pack["version"])}',
        f'author: {q(pack["author"])}',
        f'description: {q(pack["description"])}',
        '',
        'tasks:',
    ]
    out = '\n'.join(header + r.lines[1:]) + '\n'
    open(os.path.join(ROOT, 'recipe.yaml'), 'w', encoding='utf8', newline='\n').write(out)
    n = sum(1 for l in r.lines if l.startswith('  - action'))
    print(f'recipe.yaml written: {n} tasks, {len(pack["resources"])} resources')


if __name__ == '__main__':
    main()
