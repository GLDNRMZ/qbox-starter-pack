"""Extract facts about each installed resource from its code: license, commands, keybinds, config files,
dependencies, SQL, and the items the pack defines for it. Used by gen_docs.py and for review.

Usage: python tools/facts.py <server_dir> [--digest]   (--digest prints a human-readable summary)
Writes tools/.cache/facts.json
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, load_pack, load_lock  # noqa: E402
from build_items import lp, entries  # noqa: E402
from audit import manifest_entries, strip_lua_comments  # noqa: E402

LICENSES = [
    ('LGPL-3.0', r'GNU LESSER GENERAL PUBLIC LICENSE\s+Version 3'),
    ('GPL-3.0', r'GNU GENERAL PUBLIC LICENSE\s+Version 3'),
    ('GPL-2.0', r'GNU GENERAL PUBLIC LICENSE\s+Version 2'),
    ('AGPL-3.0', r'GNU AFFERO GENERAL PUBLIC LICENSE'),
    ('MIT', r'\bMIT License\b|Permission is hereby granted, free of charge'),
    ('Apache-2.0', r'Apache License,?\s+Version 2\.0'),
    ('CC-BY-NC-SA-4.0', r'Attribution-NonCommercial-ShareAlike 4\.0'),
    ('CC-BY-NC-4.0', r'Attribution-NonCommercial 4\.0'),
]


def read(p):
    try:
        return open(lp(p), encoding='utf8', errors='ignore').read()
    except (FileNotFoundError, IsADirectoryError, PermissionError):
        return ''


def detect_license(path):
    for f in os.listdir(lp(path)):
        if f.upper().startswith(('LICENSE', 'LICENCE', 'COPYING')):
            text = read(os.path.join(path, f))
            for name, pat in LICENSES:
                if re.search(pat, text, re.I):
                    return name
            if re.search(r'not allowed to redistribute|do not redistribute|don.t .*re-?upload', text, re.I):
                return 'Custom (no redistribution)'
            return 'Custom (see LICENSE file)'
    return None


def readme_terms(path):
    for f in os.listdir(lp(path)):
        if f.lower().startswith('readme'):
            t = read(os.path.join(path, f))
            if re.search(r"not allowed to redistribute|do not redistribute|Don't sell it, re-upload", t, re.I):
                return 'Custom (use on your server; no redistribution - see README)'
    return None


def lua_files(path):
    for dp, ds, fs in os.walk(lp(path)):
        ds[:] = [d for d in ds if d not in ('node_modules', 'web', 'html', 'stream', '.git')]
        for f in fs:
            if f.endswith('.lua'):
                yield os.path.join(dp, f)


def commands(path):
    cmds, keys = set(), set()
    for f in lua_files(path):
        t = strip_lua_comments(read(f))
        cmds.update(re.findall(r"""RegisterCommand\(\s*['"]([\w\-]+)['"]""", t))
        cmds.update(re.findall(r"""lib\.addCommand\(\s*['"]([\w\-]+)['"]""", t))
        cmds.update(re.findall(r"""lib\.addCommand\(\s*\{\s*['"]([\w\-]+)['"]""", t))
        for m in re.finditer(r"""RegisterKeyMapping\(\s*['"]([^'"]+)['"]\s*,\s*['"]([^'"]*)['"]\s*,\s*['"]keyboard['"]\s*,\s*['"]([^'"]*)['"]""", t):
            keys.add((m.group(3).upper(), m.group(2)))
        for m in re.finditer(r"""lib\.addKeybind\(\s*\{(.*?)\}\s*\)""", t, re.S):
            body = m.group(1)
            k = re.search(r"""defaultKey\s*=\s*['"]([^'"]+)['"]""", body)
            d = re.search(r"""description\s*=\s*['"]([^'"]+)['"]""", body)
            if k:
                keys.add((k.group(1).upper(), d.group(1) if d else ''))
    # commands registered via a config value (Config.Command = 'x') are not captured; that's fine
    return sorted(c for c in cmds if not c.startswith(('+', '-', '_'))), sorted(keys)


def config_files(path):
    out = []
    for dp, ds, fs in os.walk(lp(path)):
        ds[:] = [d for d in ds if d not in ('node_modules', 'web', 'html', 'stream', 'locales', 'locale')]
        for f in fs:
            rel = os.path.relpath(os.path.join(dp, f), lp(path)).replace('\\', '/')
            if f.endswith('.lua') and re.search(r'(^|/)(config|configs|configuration|shared/config|data)(/|\.lua$)|config', rel, re.I) \
                    and not re.search(r'(^|/)(client|server|bridge|modules)/', rel):
                out.append(rel)
    return sorted(out)[:12]


def pack_items():
    text = read(os.path.join(ROOT, 'overrides', 'resources', '[ox]', 'ox_inventory', 'data', 'items.lua'))
    sections = {}
    for m in re.finditer(r'-- ===== (.+?) =====\n(.*?)(?=\n    -- ===== |\n\}\s*$)', text, re.S):
        sections[m.group(1)] = [n for n, _ in entries(m.group(2))]
    return sections


def main():
    server = sys.argv[1]
    pack, lock = load_pack(), load_lock()
    items = pack_items()
    facts = {}
    for res in pack['resources']:
        rid = res['id']
        path = os.path.join(server, 'resources', res.get('dest') or os.path.join(res['folder'], rid))
        if res.get('flatten') or not os.path.isdir(lp(path)):
            continue
        m = manifest_text = read(os.path.join(path, 'fxmanifest.lua'))
        deps = sorted(set(manifest_entries(m, 'dependency') + manifest_entries(m, 'dependencies')))
        deps = [d for d in deps if not d.startswith('/')]
        cmds, keys = commands(path)
        lic = detect_license(path)
        terms = readme_terms(path)
        overrides = []
        ov_root = os.path.join(ROOT, 'overrides', 'resources', res['folder'], rid)
        if os.path.isdir(ov_root):
            for dp, _, fs in os.walk(ov_root):
                overrides += [os.path.relpath(os.path.join(dp, f), ov_root).replace('\\', '/') for f in fs]
        entry = lock[rid]
        facts[rid] = {
            'repo': res['repo'], 'folder': res['folder'],
            'version': (entry['release']['tag'] if entry.get('release') and entry['release'].get('assets') and res.get('source') != 'commit' else None),
            'commit': entry['commit'][:10], 'branch': entry.get('branch'),
            'license': terms if (terms and lic in (None, 'Custom (see LICENSE file)')) else (lic or terms or 'None stated'),
            'deps': deps, 'commands': cmds, 'keys': keys, 'configs': config_files(path),
            'sql': res.get('sql', []), 'items': items.get(rid, []), 'overrides': sorted(overrides),
            'replaces': res.get('replaces'), 'author': manifest_entries(manifest_text, 'author')[:1],
            'description': (manifest_entries(manifest_text, 'description') or [''])[0][:200],
        }
    os.makedirs(os.path.join(ROOT, 'tools', '.cache'), exist_ok=True)
    json.dump(facts, open(os.path.join(ROOT, 'tools', '.cache', 'facts.json'), 'w', encoding='utf8'), indent=1)
    if '--digest' in sys.argv:
        for rid, f in facts.items():
            print(f"## {rid} [{f['license']}] {f['version'] or f['commit']}  desc={f['description'][:110]!r}")
            print(f"   cmds={f['commands'][:10]} keys={f['keys'][:5]} cfg={f['configs'][:5]} ov={f['overrides']}")
    print(f'{len(facts)} resources -> tools/.cache/facts.json', file=sys.stderr)


if __name__ == '__main__':
    main()
