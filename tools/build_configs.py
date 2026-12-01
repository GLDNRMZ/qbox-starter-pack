"""Build patched config files into overrides/ from the creators' pinned files.

Each patch in tools/config_patches.py names a file (relative to the server's resources folder) and a
list of (search, replace) pairs. Every search string must occur exactly once in the pinned file, so a
creator's update that changes the file makes the build fail instead of silently skipping an edit.

Usage: python tools/build_configs.py <pristine_server_dir>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT  # noqa: E402
from build_items import lp  # noqa: E402
from config_patches import PATCHES  # noqa: E402


def main():
    server = sys.argv[1]
    failed = False
    for rel, spec in PATCHES.items():
        src = os.path.join(server, 'resources', rel)
        text = open(lp(src), encoding='utf8').read()
        # trailing whitespace is invisible in review and meaningless to Lua; drop it on both sides
        text = '\n'.join(line.rstrip() for line in text.splitlines()) + '\n'
        for search, replace in spec['edits']:
            search = '\n'.join(line.rstrip() for line in search.splitlines())
            n = text.count(search)
            if n != 1:
                print(f'PATCH FAILED {rel}: search found {n} times:\n    {search[:120]!r}')
                failed = True
                continue
            text = text.replace(search, replace)
        header = f"-- Qbox Starter Pack: {spec['why']}\n-- Built by tools/build_configs.py from the creator's file plus the edits in tools/config_patches.py.\n"
        out = os.path.join(ROOT, 'overrides', 'resources', rel)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w', encoding='utf8', newline='\n').write(header + text)
        print(f'patched {rel} ({len(spec["edits"])} edits)')
    if failed:
        sys.exit(1)


if __name__ == '__main__':
    main()
