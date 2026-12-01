"""Resolve every resource in pack.json to an exact version and write pack.lock.json.

For each repo we record:
  - commit: the default branch HEAD commit (via `git ls-remote`, no API rate limit)
  - release: the latest release tag and its .zip assets (scraped from github.com, no API)

Usage:  python tools/resolve.py            # resolve anything not yet in the lock
        python tools/resolve.py --refresh  # re-resolve everything (use when updating the pack)
        python tools/resolve.py --only id1,id2
"""
import json
import os
import re
import subprocess
import sys
import urllib.request
import concurrent.futures as cf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK = os.path.join(ROOT, 'pack.json')
LOCK = os.path.join(ROOT, 'pack.lock.json')
UA = {'User-Agent': 'qbox-starter-pack-resolver'}


def http(url, method='GET'):
    req = urllib.request.Request(url, headers=UA, method=method)
    return urllib.request.urlopen(req, timeout=30)


def head_commit(repo, branch=None):
    ref = f'refs/heads/{branch}' if branch else 'HEAD'
    out = subprocess.run(['git', 'ls-remote', f'https://github.com/{repo}', ref],
                         capture_output=True, text=True, timeout=60)
    return out.stdout.split()[0] if out.stdout else None


def default_branch(repo):
    out = subprocess.run(['git', 'ls-remote', '--symref', f'https://github.com/{repo}', 'HEAD'],
                         capture_output=True, text=True, timeout=60)
    m = re.search(r'ref: refs/heads/(\S+)\s+HEAD', out.stdout)
    return m.group(1) if m else None


def latest_release(repo):
    try:
        with http(f'https://github.com/{repo}/releases/latest') as r:
            final = r.geturl()
    except Exception:
        return None
    m = re.search(r'/releases/tag/([^/?#]+)$', final)
    if not m:
        return None
    tag = urllib.request.unquote(m.group(1))
    try:
        with http(f'https://github.com/{repo}/releases/expanded_assets/{m.group(1)}') as r:
            html = r.read().decode('utf8', 'ignore')
    except Exception:
        html = ''
    # Match any owner/repo: renamed or moved repos (e.g. ox_lib -> overextended/ox) link assets under the new path.
    assets = sorted(set(re.findall(r'/releases/download/[^"]+?/([^"/]+\.zip)"', html, re.I)))
    return {'tag': tag, 'assets': assets}


def resolve(res):
    repo = res['repo']
    # `"branch"` in pack.json pins a non-default branch (e.g. randol_multijob's qbox branch);
    # its releases are ignored because they are built from the default branch.
    branch = res.get('branch')
    return res['id'], {
        'repo': repo,
        'branch': branch or default_branch(repo),
        'commit': head_commit(repo, branch),
        'release': None if branch else latest_release(repo),
    }


def main():
    pack = json.load(open(PACK, encoding='utf8'))
    lock = json.load(open(LOCK, encoding='utf8')) if os.path.exists(LOCK) else {}
    refresh = '--refresh' in sys.argv
    only = None
    if '--only' in sys.argv:
        only = set(sys.argv[sys.argv.index('--only') + 1].split(','))

    todo = [{'id': '__base__', 'repo': pack['base']['repo']}] + pack['resources']
    todo = [r for r in todo if (only and r['id'] in only) or (not only and (refresh or r['id'] not in lock))]

    with cf.ThreadPoolExecutor(12) as ex:
        for rid, info in ex.map(resolve, todo):
            lock[rid] = info
            rel = info['release']
            print(f"{rid:26} {(info['commit'] or 'NO COMMIT')[:10]} "
                  f"{('rel ' + rel['tag'] + ' ' + ','.join(rel['assets'])) if rel else ''}")

    json.dump(dict(sorted(lock.items())), open(LOCK, 'w', encoding='utf8'), indent=2)
    print(f'\nlocked {len(lock)} entries -> {LOCK}')


if __name__ == '__main__':
    main()
