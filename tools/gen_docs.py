"""Generate docs/resources/<id>.md (installed as PACK_README.md next to each resource),
docs/resources/INDEX.md and CREDITS.md.

Facts (version, license, commands, keybinds, items, SQL, config files, overrides, dependencies) come from
tools/.cache/facts.json (run tools/facts.py on a built server first). Descriptions come from
tools/resource_docs.py.

Usage: python tools/gen_docs.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, load_pack  # noqa: E402
from resource_docs import DOCS  # noqa: E402

FACTS = os.path.join(ROOT, 'tools', '.cache', 'facts.json')
OUT = os.path.join(ROOT, 'docs', 'resources')

# Licenses GitHub shows for repos whose release zips leave out the LICENSE file.
LICENSE_FALLBACK = {
    'sd-phone': 'GPL-3.0',
    'sd-policeradar': 'GPL-3.0',
}

CATEGORY = {
    '[ox]': 'Overextended core', '[voice]': 'Voice', '[qbx]': 'Qbox', '[standalone]': 'Standalone',
    '[assets]': 'Maps & assets', '[libs]': 'Libraries', '[phone]': 'Phone & tablet', '[admin]': 'Admin',
    '[police]': 'Police', '[ems]': 'EMS', '[jobs]': 'Jobs', '[crime]': 'Crime', '[activities]': 'Activities',
    '[qol]': 'Quality of life',
}

NC_NOTE = ('Non-commercial license: free to use on your server. If you sell anything on your server (Tebex perks, '
           'priority queue), read the license or ask the creator first.')


# Plain-language summaries for custom licenses (read from the resource's LICENSE file).
LICENSE_SUMMARY = {
    'pickle_rental': 'Pickle License: free to use, including on monetized servers; changed copies may be shared only under the same license with its notices; no selling copies or putting it in a paid pack',
    'jg-stress-addon': "None stated. The code is Qbox's qbx_hud stress system (qbx_hud has no license file either), packaged by JG Scripts, who ask that the Qbox project is credited",
    'nv_loadingscreen': 'Custom (Nevera Development): use on your server, download only from the original GitHub repository, no redistribution or resale, changed or not',
}


def license_text(rid, f):
    if rid in LICENSE_SUMMARY:
        return LICENSE_SUMMARY[rid]
    lic = f['license']
    if lic == 'None stated':
        lic = LICENSE_FALLBACK.get(rid, 'Not stated in the release files. Check the repository, and ask the creator before sharing it.')
    return lic


def version_text(f):
    if f['version']:
        return f"release `{f['version']}`"
    branch = f" on branch `{f['branch']}`" if f.get('branch') and f['branch'] not in ('main', 'master') else ''
    return f"commit `{f['commit']}`{branch}"


def bullets(lines):
    return '\n'.join(f'- {x}' for x in lines)


def render(res, f, d):
    rid, repo = res['id'], res['repo']
    owner = repo.split('/')[0]
    lic = license_text(rid, f)
    L = [f'# {rid}', '',
         f'> Part of the **Qbox Starter Pack**. This page explains how `{rid}` is set up in the pack. '
         f'The creator\'s own README is in the same folder.', '',
         '| | |', '|---|---|',
         f'| Creator | [{owner}](https://github.com/{owner}) |',
         f'| Source | [github.com/{repo}](https://github.com/{repo}) |',
         f'| Version in this pack | {version_text(f)} |',
         f'| License | {lic} |',
         f"| Installed at | `resources/{res.get('dest') or res['folder'] + '/' + rid}` |"]
    if res.get('replaces'):
        L.append(f"| Replaces | `{res['replaces']}` from Qbox's default recipe |")
    L.append('')
    if 'CC-BY-NC' in lic:
        L += [f'> **Note:** {NC_NOTE}', '']

    L += ['## What it does', '', d.get('what', f.get('description') or 'See the creator\'s README in this folder.'), '']

    if d.get('play'):
        L += ['## How players use it', '', bullets(d['play']), '']

    # a doc entry can hide keys/commands the pack switched off (e.g. a seatbelt key that is not registered)
    f = dict(f, keys=[k for k in f['keys'] if k[0] not in d.get('hide_keys', [])],
             commands=[c for c in f['commands'] if c not in d.get('hide_commands', [])])
    if f['commands'] or f['keys']:
        L += ['## Commands and keys', '']
        if f['commands']:
            cmds = f['commands']
            shown = ', '.join(f'`/{c}`' for c in cmds[:15]) + (f' and {len(cmds) - 15} more (mostly admin/debug)' if len(cmds) > 15 else '')
            L.append('Commands found in the code (some are admin-only or need a job): ' + shown)
            L.append('')
        if f['keys']:
            L.append('Default keys (players can rebind them in Settings > Key Bindings > FiveM):')
            L.append('')
            L += [f'- **{k}**' + (f' - {desc}' if desc else '') for k, desc in f['keys']]
            L.append('')

    pack_lines = list(d.get('pack', []))
    if f['sql']:
        pack_lines.append('Database tables imported during install: ' + ', '.join(f'`{s}`' for s in f['sql']) + '.')
    if f['items'] and not any('item' in x.lower() for x in d.get('pack', [])):
        n = len(f['items'])
        shown = ', '.join(f'`{i}`' for i in f['items'][:8]) + (f' and {n - 8} more' if n > 8 else '')
        pack_lines.append(f'Items added to ox_inventory: {shown}.')
    if res.get('images') and not any('image' in x.lower() for x in d.get('pack', [])):
        dirs = [res['images']] if isinstance(res['images'], str) else res['images']
        pack_lines.append('Item images from ' + ', '.join(f'`{x}/`' for x in dirs) + ' are copied into `ox_inventory/web/images`.')
    if f['overrides']:
        pack_lines.append('Files replaced with the pack\'s version: ' + ', '.join(f'`{o}`' for o in f['overrides']) + '.')
    if pack_lines:
        L += ['## Set up by this pack', '', bullets(pack_lines), '']
    else:
        L += ['## Set up by this pack', '', 'Installed as the creator released it. Nothing to configure to get started.', '']

    if f['configs'] or d.get('notes'):
        L += ['## Settings worth knowing', '']
        if d.get('notes'):
            L += [bullets(d['notes']), '']
        if f['configs']:
            L += ['Config files: ' + ', '.join(f'`{c}`' for c in f['configs']), '']

    deps = [x for x in f['deps'] if x not in ('ox_lib', 'oxmysql')]
    if deps:
        L += ['## Needs these resources', '', 'Removing any of these breaks this resource: ' + ', '.join(f'`{x}`' for x in deps) + '.', '']

    L += ['## Getting help', '',
          f'- Something wrong **inside the resource** (a bug, an error naming `{rid}`): '
          f'[the creator\'s GitHub issues](https://github.com/{repo}/issues) or their Discord (linked in their README).',
          f"- Something wrong with **how the pack set it up** (missing item, wrong config): "
          f"[the Qbox Starter Pack's issues](https://github.com/{load_pack()['packRepo']}/issues).",
          '- First check `docs/troubleshooting.md` in your server folder.', '']
    return '\n'.join(L)


def main():
    facts = json.load(open(FACTS, encoding='utf8'))
    pack = load_pack()
    os.makedirs(OUT, exist_ok=True)
    rows, credits = {}, {}
    missing = []
    for res in pack['resources']:
        rid = res['id']
        if res.get('docs') is False or rid not in facts:
            continue
        d = DOCS.get(rid)
        if d is None:
            missing.append(rid)
            d = {}
        f = facts[rid]
        open(os.path.join(OUT, f'{rid}.md'), 'w', encoding='utf8', newline='\n').write(render(res, f, d))
        cat = CATEGORY.get(res.get('category') or res['folder'], res['folder'])
        what = d.get('what', '').split('. ')[0].rstrip('.')
        rows.setdefault(cat, []).append(f"| [{rid}]({rid}.md) | {what} | [{res['repo'].split('/')[0]}](https://github.com/{res['repo']}) | `{res['folder']}` |")
        owner = res['repo'].split('/')[0]
        credits.setdefault(owner, []).append((rid, res['repo'], license_text(rid, f), version_text(f)))

    idx = ['# Resources in the pack', '',
           'Every resource, grouped by what it does. In your server, `resources/` is sorted by creator instead (libraries in `[libs]`): the "Installed at" line on each page shows where it is. Click a name for how it is set up and how to use it.', '']
    for cat in [CATEGORY[k] for k in CATEGORY if CATEGORY[k] in rows]:
        idx += [f'## {cat}', '', '| Resource | What it does | Creator | Folder |', '|---|---|---|---|', *rows[cat], '']
    open(os.path.join(OUT, 'INDEX.md'), 'w', encoding='utf8', newline='\n').write('\n'.join(idx))

    cr = ['# Credits', '',
          'The Qbox Starter Pack is a recipe: it downloads every resource below from its creator\'s GitHub, at the version listed, '
          'when you install it. None of their code is stored in this repository. All credit for these resources goes to their creators. '
          'Please star their repositories and support them.', '',
          'Licenses are as found in each release. Where a creator\'s README sets its own terms (for example "use on your server, do not '
          'redistribute"), those terms apply. Resources marked non-commercial (CC-BY-NC) are free to use; if you sell anything on your server, '
          'read their license or ask the creator first.', '']
    for owner in sorted(credits, key=str.lower):
        cr += [f'## [{owner}](https://github.com/{owner})', '', '| Resource | License | Version |', '|---|---|---|']
        cr += [f'| [{rid}](https://github.com/{repo}) | {lic} | {ver} |' for rid, repo, lic, ver in credits[owner]]
        cr.append('')
    cr += ['## Item definitions', '',
           'The pack\'s `ox_inventory/data/items.lua` starts from Qbox\'s recipe list and adds the item definitions each creator publishes '
           '(README, item files, or their install docs), credited per section. A few items no creator publishes were written for the pack.',
           '',
           '## Item images', '',
           'Items with no picture of their own get one from [SwisserDev/fivem-inventory-icons](https://github.com/SwisserDev/fivem-inventory-icons) '
           "(CC0). It only fills gaps: Qbox's and each creator's own images are never replaced.", '']
    open(os.path.join(ROOT, 'CREDITS.md'), 'w', encoding='utf8', newline='\n').write('\n'.join(cr))
    print(f'{sum(len(v) for v in rows.values())} resource docs, INDEX.md, CREDITS.md written')
    if missing:
        print('No hand-written docs for:', ', '.join(missing))


if __name__ == '__main__':
    main()
