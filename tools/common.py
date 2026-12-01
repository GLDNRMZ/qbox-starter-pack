"""Shared helpers for the pack tools."""
import json
import os
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {'User-Agent': 'qbox-starter-pack-tools'}


def load_pack():
    return json.load(open(os.path.join(ROOT, 'pack.json'), encoding='utf8'))


def load_lock():
    return json.load(open(os.path.join(ROOT, 'pack.lock.json'), encoding='utf8'))


def repo_name(repo):
    return repo.split('/')[1]


def source_for(res, lock_entry):
    """Decide how a resource is downloaded.

    Returns a dict:
      kind='release' -> url of a pinned release zip
      kind='commit'  -> url of a codeload zip for the pinned commit; extracts to '<repo>-<sha>/'
    A resource uses its release zip when it has one (release zips carry built UIs),
    unless pack.json forces `"source": "commit"`.
    """
    rel = lock_entry.get('release') or {}
    forced = res.get('source')
    assets = rel.get('assets') or []
    if forced != 'commit' and assets:
        asset = res.get('asset') or _pick_asset(res['id'], assets)
        return {
            'kind': 'release',
            'tag': rel['tag'],
            'asset': asset,
            'url': f"https://github.com/{res['repo']}/releases/download/{rel['tag']}/{asset}",
        }
    if forced == 'release':
        raise SystemExit(f"{res['id']}: marked as release but no release zip was found")
    sha = lock_entry['commit']
    return {
        'kind': 'commit',
        'sha': sha,
        'url': f"https://codeload.github.com/{res['repo']}/zip/{sha}",
        'top': f"{repo_name(res['repo'])}-{sha}",
    }


def _pick_asset(rid, assets):
    for a in assets:
        if a.lower() == f'{rid.lower()}.zip':
            return a
    for a in assets:
        if a.lower().startswith(rid.lower()):
            return a
    return assets[0]


def download(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return dest
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r, open(dest + '.part', 'wb') as f:
        f.write(r.read())
    os.replace(dest + '.part', dest)
    return dest
