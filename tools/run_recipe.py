"""Run recipe.yaml locally, mimicking txAdmin's recipe engine, to produce a server folder.

Database tasks are logged rather than run (use --sql-out to collect the SQL in execution order).
The pack's own zip (packRepo @ packTag) is built from this working tree, so unpublished
changes can be tested before tagging a release.

Usage:
  python tools/run_recipe.py <out_dir> --cache <dir> [--sql-out file.sql]
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, load_pack, download  # noqa: E402
from gen_recipe import tag_archive_folder  # noqa: E402

PACK_FILES = ['server', 'overrides', 'pack-resources', 'sql', 'docs']


def build_pack_zip(dest):
    pack = load_pack()
    top = tag_archive_folder(pack['packRepo'], pack['packTag'])
    with zipfile.ZipFile(dest, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr(top + '/', '')
        for part in PACK_FILES:
            base = os.path.join(ROOT, part)
            for dirpath, _, files in os.walk(base):
                for f in files:
                    full = os.path.join(dirpath, f)
                    rel = os.path.relpath(full, ROOT).replace(os.sep, '/')
                    z.write(full, f'{top}/{rel}')


def safe(base, p):
    norm = os.path.normpath(p)
    if norm.startswith('..'):
        raise SystemExit(f'path escapes base: {p}')
    full = os.path.abspath(os.path.join(base, norm))
    # Node (txAdmin) handles long Windows paths on its own; Python needs the \\?\ prefix.
    if os.name == 'nt' and not full.startswith('\\\\?\\'):
        full = '\\\\?\\' + full
    return full


def move(src, dest, overwrite):
    if not os.path.exists(src):
        raise FileNotFoundError(src)
    if os.path.exists(dest):
        if not overwrite:
            raise FileExistsError(dest)
        if os.path.isdir(dest):
            shutil.rmtree(dest)
        else:
            os.remove(dest)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.move(src, dest)


def copy(src, dest, overwrite):
    # fs-extra copy: merges directories; with overwrite false keeps existing files
    if not os.path.exists(src):
        raise FileNotFoundError(src)
    if os.path.isdir(src):
        for dirpath, _, files in os.walk(src):
            rel = os.path.relpath(dirpath, src)
            target = dest if rel == '.' else os.path.join(dest, rel)
            os.makedirs(target, exist_ok=True)
            for f in files:
                d = os.path.join(target, f)
                if overwrite or not os.path.exists(d):
                    shutil.copy2(os.path.join(dirpath, f), d)
    else:
        if overwrite or not os.path.exists(dest):
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.copy2(src, dest)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--cache', required=True)
    ap.add_argument('--sql-out')
    ap.add_argument('--pristine', action='store_true',
                    help="skip the pack's overrides, giving the creators' files as pinned (input for the build_* tools)")
    a = ap.parse_args()

    recipe = json.loads(subprocess.run(
        ['node', os.path.join(ROOT, 'tools', 'yaml2json.mjs'), os.path.join(ROOT, 'recipe.yaml')],
        capture_output=True, text=True, check=True).stdout)
    pack = load_pack()
    pack_url = f"https://codeload.github.com/{pack['packRepo']}/zip/refs/tags/{pack['packTag']}"

    out = a.out
    if os.path.exists(out) and os.listdir(out):
        raise SystemExit(f'{out} is not empty; pick a fresh folder')
    os.makedirs(out, exist_ok=True)
    sql_log = []
    zips = os.path.join(a.cache, 'urlcache')

    for n, t in enumerate(recipe['tasks'], 1):
        act = t['action']
        if a.pristine and act == 'copy_path' and t['src'].startswith('./tmp/pack/overrides'):
            continue
        try:
            if act == 'download_file':
                dest = safe(out, t['path'])
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                if t['url'] == pack_url:
                    build_pack_zip(dest)
                else:
                    cached = os.path.join(zips, t['url'].replace('https://', '').replace('/', '_'))
                    download(t['url'], cached)
                    shutil.copy2(cached, dest)
            elif act == 'unzip':
                with zipfile.ZipFile(safe(out, t['src'])) as z:
                    z.extractall(safe(out, t['dest']))
            elif act == 'move_path':
                move(safe(out, t['src']), safe(out, t['dest']), t.get('overwrite') in (True, 'true'))
            elif act == 'copy_path':
                copy(safe(out, t['src']), safe(out, t['dest']), t.get('overwrite') in (True, 'true'))
            elif act == 'remove_path':
                p = safe(out, t['path'])
                if os.path.isdir(p):
                    shutil.rmtree(p)
                elif os.path.exists(p):
                    os.remove(p)
            elif act == 'ensure_dir':
                os.makedirs(safe(out, t['path']), exist_ok=True)
            elif act == 'write_file':
                p = safe(out, t['file'])
                os.makedirs(os.path.dirname(p), exist_ok=True)
                open(p, 'a' if t.get('append') in (True, 'true') else 'w', encoding='utf8').write(t['data'])
            elif act == 'replace_string':
                # txAdmin: original.replace(new RegExp(search, 'g'), replace). The patterns the pack uses are
                # plain enough that Python's re reads them the same; the replacement is taken literally.
                files = t['file'] if isinstance(t['file'], list) else [t['file']]
                for fp in files:
                    p = safe(out, fp)
                    text = open(p, encoding='utf8', newline='').read()
                    text, count = re.subn(t['search'], lambda _m: t['replace'], text)
                    if count == 0:
                        # txAdmin would silently do nothing; for the pack that means a creator changed the file
                        raise ValueError(f"replace_string matched nothing in {fp}: {t['search']!r}")
                    open(p, 'w', encoding='utf8', newline='').write(text)
            elif act == 'connect_database':
                pass
            elif act == 'query_database':
                if 'file' in t:
                    p = safe(out, t['file'])
                    sql_log.append(f'-- >>> {t["file"]}\n' + open(p, encoding='utf8', errors='replace').read())
                else:
                    sql_log.append(f'-- >>> inline\n{t["query"]}')
            elif act == 'waste_time':
                pass
            else:
                raise SystemExit(f'unsupported action {act}')
        except Exception as e:
            print(f'FAILED task #{n} {act}: {json.dumps(t)}\n  -> {type(e).__name__}: {e}')
            sys.exit(1)

    if a.sql_out:
        open(a.sql_out, 'w', encoding='utf8').write('\n\n'.join(sql_log))
    print(f'OK: {len(recipe["tasks"])} tasks ran, server at {out}')


if __name__ == '__main__':
    main()
