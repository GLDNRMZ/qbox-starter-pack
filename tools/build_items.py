"""Build the pack's ox_inventory/data/items.lua.

Starts from Qbox's base items.lua and appends item definitions published by each resource's
creator (in their README, an items file, or their install docs), grouped by resource with credit.
Items already defined earlier (Qbox base first) are skipped, so the first definition wins.

Sources are listed in tools/item_sources.json:
  { "<resource id>": ["<path relative to the server's resources dir or an absolute path>", ...] }
Only ox_inventory-format blocks are taken: ['name'] = { label = ..., weight = ..., ... }.

Usage: python tools/build_items.py <server_dir> <qbox_base_items.lua> [--extra-dir DIR]
Writes overrides/resources/[ox]/ox_inventory/data/items.lua and prints a summary.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, load_pack, download  # noqa: E402

OUT = os.path.join(ROOT, 'overrides', 'resources', '[ox]', 'ox_inventory', 'data', 'items.lua')
OUT_WEAPONS = os.path.join(os.path.dirname(OUT), 'weapons.lua')
SOURCES = os.path.join(ROOT, 'tools', 'item_sources.json')
EXTRA = os.path.join(ROOT, 'tools', 'items_extra.lua')

# ['name'] = {   or   ["name"] = {   or a bare   name = {   at the start of a line (Jimathy's docs use this)
KEY_RE = re.compile(r"""(?:\[\s*(['"])(?P<q>[\w\-]+)\1\s*\]|(?m:^[ \t]*)(?P<b>[A-Za-z_]\w*))\s*=\s*\{""")


def lp(p):
    if os.name == 'nt' and not p.startswith('\\\\?\\'):
        return '\\\\?\\' + os.path.normpath(os.path.abspath(p))
    return p


def read_text(p):
    return open(lp(p), encoding='utf8', errors='ignore').read()


def entries(text):
    """Yield (name, full_entry_text) for every ['name'] = { ... } table whose body has a label."""
    i = 0
    while True:
        m = KEY_RE.search(text, i)
        if not m:
            return
        start, depth, j = m.start(), 0, m.end() - 1
        in_str = None
        while j < len(text):
            c = text[j]
            if in_str:
                if c == '\\':
                    j += 2
                    continue
                if c == in_str:
                    in_str = None
            elif c in '"\'':
                in_str = c
            elif c == '{':
                depth += 1
            elif c == '}':
                depth -= 1
                if depth == 0:
                    break
            j += 1
        body = text[start:j + 1]
        i = j + 1
        if re.search(r'\blabel\s*=', body) and re.search(r'\bweight\s*=', body):
            yield (m.group("q") or m.group("b")), body


def code_blocks(text):
    # fences may carry a title, e.g. ```lua [ox_inventory]
    blocks = re.findall(r'```[^\n]*\n(.*?)```', text, re.S)
    return blocks or [text]


def ox_blocks(text, path):
    """Return ox-format item text from a file. Markdown: only code blocks that look like ox format."""
    if path.lower().endswith(('.md', '.txt')):
        out = []
        for b in code_blocks(text):
            # skip qb-core shared items (they use `name = ` and `useable =` and `['x'] = {['name']`)
            if re.search(r"\['name'\]\s*=|\buseable\s*=|\bshouldClose\s*=", b):
                continue
            if KEY_RE.search(b):
                out.append(b)
        return '\n'.join(out)
    return text


QB_FIELD = re.compile(r"""\[\s*['"](\w+)['"]\s*\]\s*=\s*(?:(['"])(.*?)\2|([\w.\-]+))""")


def qb_to_ox(text):
    """Convert qb-core shared item lines (['x'] = {['name'] = 'x', ['label'] = ...}) to ox_inventory entries."""
    out = []
    for line in text.splitlines():
        m = re.match(r"""\s*\[\s*['"]([\w\-]+)['"]\s*\]\s*=\s*\{(.*)\}\s*,?\s*$""", line)
        if not m:
            continue
        f = {k: (s if q else v) for k, q, s, v in QB_FIELD.findall(m.group(2))}
        if 'label' not in f:
            continue
        unique = f.get('unique') == 'true'
        parts = [f"label = {json.dumps(f['label'])}", f"weight = {f.get('weight', '0')}",
                 f"stack = {'false' if unique else 'true'}", f"close = {f.get('shouldClose', 'true')}"]
        if f.get('description'):
            parts.append(f"description = {json.dumps(f['description'])}")
        if f.get('image'):
            parts.append(f"client = {{ image = {json.dumps(f['image'])} }}")
        out.append(f"['{m.group(1)}'] = {{ {', '.join(parts)} }},")
    return '\n'.join(out)


def normalize(body):
    lines = body.strip().splitlines()
    first = lines[0].strip()
    rest = [l.rstrip() for l in lines[1:]]
    # re-indent to 4 spaces for the entry, 8 for fields, based on minimal indent of the rest
    ind = min((len(l) - len(l.lstrip()) for l in rest if l.strip()), default=0)
    fixed = ['    ' + first] + [('    ' + l[ind:] if l.strip() else '') for l in rest]
    if fixed[-1].strip() == '}':
        fixed[-1] = '    },'
    elif not fixed[-1].rstrip().endswith(','):
        fixed[-1] = fixed[-1].rstrip() + ','
    return '\n'.join(fixed)


def main():
    server, base_items = sys.argv[1], sys.argv[2]
    sources = json.load(open(SOURCES, encoding='utf8'))
    pack_ids = [r['id'] for r in load_pack()['resources']]
    base = open(base_items, encoding='utf8').read().rstrip()
    assert base.endswith('}'), 'unexpected base items.lua ending'
    seen = {name for name, _ in entries(base)}
    sections = []
    summary = {}

    def add_section(title, credit, text, only=None):
        added, skipped = [], []
        for name, body in entries(text):
            if only is not None and name not in only:
                continue
            if name in seen:
                skipped.append(name)
                continue
            seen.add(name)
            added.append(normalize(body))
        if added:
            sections.append(f'\n    -- ===== {title} =====\n    -- {credit}\n' + '\n\n'.join(added))
        return len(added), skipped

    def source_text(rid):
        text = ''
        for src in sources[rid]['files']:
            if src.startswith('https://'):
                # creator's install docs (Jimathy's GitBook, Samuel's docs) fetched as markdown/lua
                p = os.path.join(ROOT, 'tools', '.cache', re.sub(r'[^\w.\-]', '_', src[8:]))
                download(src, p)
            elif src.startswith('pack:'):
                # a file written for the pack, relative to the repository root
                p = os.path.join(ROOT, src[5:])
            else:
                p = src if os.path.isabs(src) else os.path.join(server, 'resources', src)
            raw = open(lp(p), encoding='utf8', errors='ignore').read()
            if sources[rid].get('format') == 'qb':
                text += '\n' + qb_to_ox('\n'.join(code_blocks(raw)))
            else:
                text += '\n' + ox_blocks(raw, p)
        return text

    order = sorted(sources, key=lambda k: pack_ids.index(k) if k in pack_ids else 999)
    weapon_sections = []
    for rid in order:
        if sources[rid].get('target') == 'weapons':
            continue
        n, skipped = add_section(rid, sources[rid]['credit'], source_text(rid), sources[rid].get('only'))
        summary[rid] = (n, skipped)

    # weapons.lua: insert creator-published weapons at the top of the Weapons table of the pinned ox_inventory
    weapons_base = read_text(os.path.join(server, 'resources', '[ox]', 'ox_inventory', 'data', 'weapons.lua'))
    existing_weapons = {name for name, _ in entries(weapons_base)}
    for rid in order:
        if sources[rid].get('target') != 'weapons':
            continue
        added = [normalize(b).replace('\n    ', '\n        ').replace('    [', '        [', 1)
                 for name, b in entries(source_text(rid)) if name not in existing_weapons]
        if added:
            weapon_sections.append(f'        -- ===== {rid} =====\n        -- {sources[rid]["credit"]}\n' + '\n'.join(added))
        summary[rid] = (len(added), [])
    if weapon_sections:
        m = re.search(r'Weapons\s*=\s*\{\n', weapons_base)
        assert m, 'Weapons table not found in ox_inventory weapons.lua'
        out_w = (weapons_base[:m.end()] + '\n'.join(weapon_sections) + '\n\n' + weapons_base[m.end():])
        open(OUT_WEAPONS, 'w', encoding='utf8', newline='\n').write(out_w)

    if os.path.exists(EXTRA):
        n, skipped = add_section('Starter pack additions',
                                 'Items used by resources whose creators do not publish ox_inventory definitions. Written for this pack.',
                                 open(EXTRA, encoding='utf8').read())
        summary['(pack extras)'] = (n, skipped)

    header = ('-- Qbox Starter Pack items.lua\n'
              '-- Base: Qbox txAdminRecipe items.lua. Below the base list, items are grouped by the resource that\n'
              '-- uses them, using the definitions each creator publishes. Generated by tools/build_items.py.\n\n')
    out = header + base[:-1].rstrip() + '\n' + '\n'.join(sections) + '\n}\n'
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf8', newline='\n').write(out)
    for rid, (n, skipped) in summary.items():
        print(f'{rid:26} +{n:<4} {"(already defined: " + ", ".join(skipped[:8]) + ("..." if len(skipped) > 8 else "") + ")" if skipped else ""}')
    print(f'\n{len(seen)} items total -> {OUT}')


if __name__ == '__main__':
    main()
