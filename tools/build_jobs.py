"""Build the pack's qbx_core/shared/jobs.lua: the pinned qbx_core jobs plus tools/jobs_extra.lua.

Usage: python tools/build_jobs.py <server_dir>
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT  # noqa: E402
from build_items import lp, entries  # noqa: E402

OUT = os.path.join(ROOT, 'overrides', 'resources', '[qbx]', 'qbx_core', 'shared', 'jobs.lua')
EXTRA = os.path.join(ROOT, 'tools', 'jobs_extra.lua')
# Qbox jobs the pack removes because nothing in the pack gives them gameplay
REMOVE = {'hotdog': 'no hot dog script in the pack'}


def main():
    base_path = os.path.join(sys.argv[1], 'resources', '[qbx]', 'qbx_core', 'shared', 'jobs.lua')
    base = open(lp(base_path), encoding='utf8').read().rstrip()
    assert base.endswith('}'), 'unexpected qbx_core jobs.lua ending'
    extra = open(EXTRA, encoding='utf8').read().rstrip()
    # jobs_extra.lua is a valid `return { ... }` file; take what is inside the table
    m = re.search(r'return\s*\{\n(.*)\n\}\s*$', extra, re.S)
    assert m, 'jobs_extra.lua must be `return { ... }`'
    extra = m.group(1).rstrip()
    for name in REMOVE:
        pattern = r"\n    \['" + re.escape(name) + r"'\] = \{.*?\n    \},\n"
        base, n = re.subn(pattern, "\n", base, count=1, flags=re.S)
        if n != 1:
            raise SystemExit(f'job {name} to remove was not found in qbx_core jobs.lua')
    existing = set(re.findall(r"^    \['([\w\-]+)'\]\s*=\s*\{", base, re.M))
    for name in re.findall(r"^    \['([\w\-]+)'\]\s*=\s*\{", extra, re.M):
        if name in existing:
            raise SystemExit(f'job {name} already exists in qbx_core jobs.lua; remove it from jobs_extra.lua')
    header = '-- Qbox Starter Pack: qbx_core jobs plus the jobs pack resources need (tools/jobs_extra.lua).\n'
    out = header + base[:-1].rstrip() + '\n\n' + extra + '\n}\n'
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf8', newline='\n').write(out)
    print(f'jobs.lua written with {len(existing)} base jobs + extras -> {OUT}')


if __name__ == '__main__':
    main()
