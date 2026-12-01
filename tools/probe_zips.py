"""Download every pinned zip into a cache dir and report its top-level layout.

Usage: python tools/probe_zips.py <cache_dir>
Writes <cache_dir>/layout.json: {id: {kind, top_entries, has_manifest_at_root, manifest_dirs}}
"""
import json
import os
import sys
import zipfile
import concurrent.futures as cf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load_pack, load_lock, source_for, download  # noqa: E402


def probe(res, lock, cache):
    src = source_for(res, lock[res['id']])
    path = os.path.join(cache, 'zips', f"{res['id']}__{os.path.basename(src['url'])}")
    if not path.endswith('.zip'):
        path += '.zip'
    try:
        download(src['url'], path)
    except Exception as e:
        return res['id'], {'error': str(e), 'url': src['url']}
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
    tops = sorted({n.split('/')[0] + ('/' if '/' in n else '') for n in names})
    manifests = sorted({os.path.dirname(n) for n in names if n.endswith('fxmanifest.lua')})
    return res['id'], {
        'kind': src['kind'], 'url': src['url'], 'zip': path,
        'top_entries': tops[:12], 'manifest_dirs': manifests[:12],
    }


def main():
    cache = sys.argv[1]
    pack, lock = load_pack(), load_lock()
    out = {}
    with cf.ThreadPoolExecutor(10) as ex:
        for rid, info in ex.map(lambda r: probe(r, lock, cache), pack['resources']):
            out[rid] = info
            if 'error' in info:
                print(f'{rid:26} ERROR {info["error"]} {info["url"]}')
            else:
                print(f"{rid:26} {info['kind']:7} tops={info['top_entries'][:4]} manifests={info['manifest_dirs'][:3]}")
    json.dump(out, open(os.path.join(cache, 'layout.json'), 'w'), indent=1)

    # Record release-zip layouts in the lock so the recipe generator knows what to move after unzipping.
    # dirs = top-level folders holding an fxmanifest.lua; [''] means the zip has the resource at its root.
    for rid, info in out.items():
        if info.get('kind') != 'release':
            continue
        dirs = sorted({d.split('/')[0] for d in info['manifest_dirs'] if d.count('/') == 0})
        lock[rid]['release']['dirs'] = dirs
    from common import ROOT
    json.dump(dict(sorted(lock.items())), open(os.path.join(ROOT, 'pack.lock.json'), 'w', encoding='utf8'), indent=2)


if __name__ == '__main__':
    main()
