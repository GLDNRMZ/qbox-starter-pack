"""Static checks over a server folder produced by run_recipe.py.

Reports:
  - resources without an fxmanifest.lua, and duplicate resource names
  - dependencies that no installed resource satisfies (by name or `provide`)
  - ui_page / files that the manifest references but that do not exist (usually an unbuilt UI)
  - .sql files shipped by resources that the recipe never imports
  - item names used by code that no items.lua defines
  - job names used by code that qbx_core's jobs.lua does not define

Usage: python tools/audit.py <server_dir> [--sql <imported.sql>] [--section deps,ui,sql,items,jobs]
"""
import argparse
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load_pack  # noqa: E402


def lp(p):
    """Long-path-safe absolute path. \\\\?\\ paths are not normalized by Windows, so normalize first."""
    if os.name != 'nt':
        return p
    if p.startswith('\\\\?\\'):
        return '\\\\?\\' + os.path.normpath(p[4:])
    return '\\\\?\\' + os.path.normpath(os.path.abspath(p))


def read(p):
    try:
        return open(lp(p), encoding='utf8', errors='ignore').read()
    except (FileNotFoundError, IsADirectoryError):
        return ''


def find_resources(root):
    res = {}
    for dirpath, dirs, files in os.walk(lp(os.path.join(root, 'resources'))):
        if 'fxmanifest.lua' in files or '__resource.lua' in files:
            name = os.path.basename(dirpath)
            res.setdefault(name, []).append(dirpath)
            dirs[:] = []  # resources don't nest
        else:
            dirs[:] = [d for d in dirs if d not in ('node_modules', '.git')]
    return res


def manifest_text(path):
    return read(os.path.join(path, 'fxmanifest.lua')) or read(os.path.join(path, '__resource.lua'))


def strip_lua_comments(s):
    s = re.sub(r'--\[(=*)\[.*?\]\1\]', '', s, flags=re.S)
    return re.sub(r'--[^\n]*', '', s)


def lua_strings(block):
    return re.findall(r"""['"]([^'"\n]+)['"]""", block)


def manifest_entries(m, key):
    """Return strings from `key 'x'`, `key { 'a', 'b' }` and `key('x')` forms."""
    m = strip_lua_comments(m)
    out = []
    for mm in re.finditer(rf'(?<![\w.]){key}\s*(\{{.*?\}}|\(?\s*[\'"][^\'"]+[\'"]\s*\)?)', m, re.S):
        out += lua_strings(mm.group(1))
    return out


def iter_code(path, exts=('.lua',)):
    for dirpath, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d not in ('node_modules', '.git', 'web', 'html', 'ui', 'nui', 'stream')]
        for f in files:
            if f.endswith(exts):
                yield os.path.join(dirpath, f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('server')
    ap.add_argument('--sql', help='concatenated SQL the recipe imports (from run_recipe --sql-out)')
    ap.add_argument('--section', default='deps,ui,sql,items,jobs')
    a = ap.parse_args()
    sections = set(a.section.split(','))
    resources = find_resources(a.server)
    pack_ids = {r['id'] for r in load_pack()['resources']}

    print(f'== {len(resources)} resources found')
    dups = {k: v for k, v in resources.items() if len(v) > 1}
    for k, v in dups.items():
        print(f'DUPLICATE {k}: {v}')

    provided = set(resources)
    for name, paths in resources.items():
        provided.update(manifest_entries(manifest_text(paths[0]), 'provide'))

    if 'deps' in sections:
        print('\n== Unsatisfied dependencies')
        for name, paths in sorted(resources.items()):
            m = manifest_text(paths[0])
            deps = manifest_entries(m, 'dependency') + manifest_entries(m, 'dependencies')
            deps += [x.split('/')[0][1:] for x in re.findall(r"""['"](@[\w\-]+)/""", strip_lua_comments(m))]
            for d in sorted(set(deps)):
                base = d.split('/')[0].lstrip('@')
                if base.startswith('/') or base in provided or base.startswith('/server') or base.startswith('/onesync') or base.startswith('/gameBuild') or base.startswith('/native'):
                    continue
                if d.startswith('/'):
                    continue
                print(f'  {name:28} needs {d}')

    print('\n== .cfg lines FiveM will misread (semicolons outside quotes, empty set values)')
    for cfg in sorted(glob.glob(os.path.join(a.server, '*.cfg'))):
        for n, line in enumerate(open(cfg, encoding='utf8', errors='ignore'), 1):
            outside = re.sub(r'"[^"]*"', '""', line)
            if ';' in outside:
                print(f'  {os.path.basename(cfg)}:{n}: semicolon starts a new command: {line.strip()[:90]}')
            if '\t' in line.split('#')[0]:
                print(f'  {os.path.basename(cfg)}:{n}: tab character (FiveM does not split on tabs: "Argument count mismatch"): {line.strip()[:90]}')
            if re.match(r'\s*set[rs]?\s+\S+\s+""\s*(#.*)?$', line):
                print(f'  {os.path.basename(cfg)}:{n}: empty value ("Argument count mismatch"): {line.strip()[:90]}')

    if 'deps' in sections:
        print('\n== Files included from other resources (@resource/file) that do not exist')
        for name, paths in sorted(resources.items()):
            m = strip_lua_comments(manifest_text(paths[0]))
            for inc in sorted(set(re.findall(r"""['"]@([\w\-]+)/([^'"]+)['"]""", m))):
                res_name, rel = inc
                if '*' in rel or res_name not in resources:
                    continue
                if not os.path.exists(lp(os.path.join(resources[res_name][0], rel))):
                    print(f'  {name:28} includes @{res_name}/{rel} (missing)')

    if 'ui' in sections:
        print('\n== Missing ui_page / files (often an unbuilt web UI)')
        for name, paths in sorted(resources.items()):
            p = paths[0]
            m = strip_lua_comments(manifest_text(p))
            refs = manifest_entries(m, 'ui_page')
            for f in manifest_entries(m, 'files'):
                if '*' not in f and not f.startswith('@'):
                    refs.append(f)
            globbed = [f for f in manifest_entries(m, 'files') if '*' in f]
            for f in refs:
                if f.startswith('http') or f.startswith('nui://'):
                    continue
                if not os.path.exists(lp(os.path.join(p, f.split("?")[0]))):
                    print(f'  {name:28} missing {f}')
            for g in globbed:
                if not glob.glob(glob.escape(os.path.normpath(p)) + os.sep + os.path.normpath(g), recursive=True):
                    print(f'  {name:28} glob matches nothing: {g}')

    if 'sql' in sections:
        print('\n== SQL files the recipe does not import')
        imported = read(a.sql) if a.sql else ''
        imported_names = set(re.findall(r'-- >>> (\S+)', imported))
        for name, paths in sorted(resources.items()):
            for dirpath, _, files in os.walk(paths[0]):
                for f in files:
                    if f.lower().endswith('.sql'):
                        rel = os.path.relpath(os.path.join(dirpath, f), lp(a.server)).replace('\\', '/')
                        if not any(rel in x or x.endswith(rel) for x in imported_names):
                            print(f'  {name:28} {rel}')

    if 'items' in sections:
        print('\n== Items used in code but not defined (ox_inventory data/items.lua + weapons)')
        oxinv = resources.get('ox_inventory', [None])[0]
        defined = set()
        from build_items import entries  # same parser the item builder uses (handles bare keys)
        for f in ('data/items.lua', 'data/weapons.lua'):
            defined.update(name for name, _ in entries(read(os.path.join(oxinv, f))))
            defined.update(re.findall(r"""\[\s*['"]([\w\-]+)['"]\s*\]\s*=\s*\{""", read(os.path.join(oxinv, f))))
        defined.update(k.lower() for k in list(defined))
        noise = {'count', 'slots', 'c', 'chair'}
        # resources may also register items in their own data files read by an installer; ignore those here
        item_pat = re.compile(
            r"""(?:AddItem|RemoveItem|HasItem|GetItemCount|Search|CanCarryItem|GetItem|hasItem|addItem|removeItem|"""
            r"""HasItems|ItemCount|getItemCount|registerUsableItem|RegisterUsableItem|CreateUseableItem|CreateUsableItem)\s*\(\s*"""
            r"""(?:[\w.\[\]:]+\s*,\s*)?(?:['"](?:count|slots)['"]\s*,\s*)?['"]([\w\-]+)['"]""")
        cfg_pat = re.compile(r"""\b(?:item|itemName|requiredItem|requireditem|reward|rewardItem|neededItem)\s*=\s*['"]([\w\-]+)['"]""")
        report = {}
        for name, paths in sorted(resources.items()):
            if name in ('ox_inventory', 'qbx_core', 'community_bridge', 'jim_bridge', 'sd_lib', 'bl_bridge', 'ps_lib', 'ox_lib'):
                continue
            used = set()
            for f in iter_code(paths[0]):
                t = read(f)
                used.update(item_pat.findall(t))
                used.update(cfg_pat.findall(t))
            missing = sorted(i for i in used if i.lower() not in defined and not i.lower().startswith('weapon_')
                             and i not in noise and i not in ('money', 'cash', 'bank', 'black_money', 'markedbills', 'item', 'x', 'name'))
            if missing:
                report[name] = missing
                print(f'  {name:28} {", ".join(missing)}')
        json.dump(report, open(os.path.join(os.path.dirname(os.path.abspath(a.sql or a.server)), 'missing_items.json'), 'w'), indent=1)

    if 'jobs' in sections:
        print('\n== Job names used in code but not in qbx_core/shared/jobs.lua')
        core = resources.get('qbx_core', [None])[0]
        jobs_txt = read(os.path.join(core, 'shared', 'jobs.lua'))
        defined_jobs = set(re.findall(r"""\[\s*['"]([\w\-]+)['"]\s*\]\s*=\s*\{\s*\n?\s*label""", jobs_txt))
        defined_jobs |= set(re.findall(r"""^\s{4}\[?['"]?([\w\-]+)['"]?\]?\s*=\s*\{""", jobs_txt, re.M))
        job_pat = re.compile(r"""(?:job\.name\s*[~=]=\s*|\bjob\s*=\s*|\bJob\s*=\s*|jobName\s*=\s*|\bjobs?\s*=\s*\{\s*)['"]([\w\-]+)['"]""")
        for name, paths in sorted(resources.items()):
            if not name.startswith(('qbx_',)) and name not in pack_ids:
                continue
            used = set()
            for f in iter_code(paths[0]):
                used.update(job_pat.findall(read(f)))
            missing = sorted(j for j in used if j not in defined_jobs and j not in ('unemployed', 'none', 'all'))
            if missing:
                print(f'  {name:28} {", ".join(missing)}')

    if dups:
        print('\nFAILED: duplicate resource names (a stale overrides/ folder from a moved resource?)')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
