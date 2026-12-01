"""Run the whole pack build and verification in order.

  1. probe zip layouts (fills pack.lock.json release dirs)       tools/probe_zips.py
  2. generate recipe.yaml                                          tools/gen_recipe.py
  3. install a PRISTINE server (creators' files, no overrides)     tools/run_recipe.py --pristine
  4. build generated overrides from the pristine files             build_items / build_jobs / build_sql / build_configs
  5. install the FULL server (with overrides) from a fresh folder  tools/run_recipe.py
  6. verify: Lua syntax of every override, then the static audit   tools/check_lua.mjs, tools/audit.py

Usage: python tools/build.py <work_dir> [--db host:port:user:password]
  --db runs every SQL import against a real, THROWAWAY MySQL/MariaDB server (tools/test_sql.mjs).
  <work_dir> holds the download cache and the two test servers. Re-runs reuse the cache.
Run tools/resolve.py first when you want newer versions of the resources.
"""
import os
import shutil
import subprocess
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
PY = [sys.executable, '-I']


def run(*args):
    print('\n>>', ' '.join(os.path.basename(a) if os.path.isabs(a) else a for a in args), flush=True)
    subprocess.run(list(args), check=True, cwd=ROOT)


def fresh(path):
    if os.path.exists(path):
        shutil.rmtree('\\\\?\\' + os.path.abspath(path) if os.name == 'nt' else path)
    return path


def main():
    work = os.path.abspath(sys.argv[1])
    cache = os.path.join(work, 'cache')
    pristine = fresh(os.path.join(work, 'server-pristine'))
    full = fresh(os.path.join(work, 'server'))
    base_items = None

    run(*PY, os.path.join(TOOLS, 'probe_zips.py'), cache)
    run(*PY, os.path.join(TOOLS, 'gen_recipe.py'))
    run(*PY, os.path.join(TOOLS, 'run_recipe.py'), pristine, '--cache', cache, '--pristine')

    # Qbox's base items.lua comes from the base recipe repo, which the recipe moves to ./tmp and deletes;
    # take it from the cached base zip instead.
    import zipfile
    import json
    lock = json.load(open(os.path.join(ROOT, 'pack.lock.json'), encoding='utf8'))
    base_url = f"https://codeload.github.com/Qbox-project/txAdminRecipe/zip/{lock['__base__']['commit']}"
    zpath = os.path.join(cache, 'urlcache', base_url.replace('https://', '').replace('/', '_'))
    with zipfile.ZipFile(zpath) as z:
        name = next(n for n in z.namelist() if n.endswith('/items.lua') and n.count('/') == 1)
        base_items = os.path.join(work, 'qbox-base-items.lua')
        open(base_items, 'wb').write(z.read(name))

    run(*PY, os.path.join(TOOLS, 'build_items.py'), pristine, base_items)
    run(*PY, os.path.join(TOOLS, 'build_jobs.py'), pristine)
    run(*PY, os.path.join(TOOLS, 'build_sql.py'), pristine)
    run(*PY, os.path.join(TOOLS, 'build_configs.py'), pristine)

    run(*PY, os.path.join(TOOLS, 'run_recipe.py'), full, '--cache', cache, '--sql-out', os.path.join(work, 'server.sql'))
    run('node', os.path.join(TOOLS, 'check_lua.mjs'), os.path.join(ROOT, 'overrides'), os.path.join(ROOT, 'pack-resources'))
    run(*PY, os.path.join(TOOLS, 'audit.py'), full, '--sql', os.path.join(work, 'server.sql'))
    if '--db' in sys.argv:
        # Run every SQL import against a real (throwaway!) MySQL/MariaDB server: host:port:user:password
        db = sys.argv[sys.argv.index('--db') + 1].split(':')
        run('node', os.path.join(TOOLS, 'test_sql.mjs'), os.path.join(work, 'server.sql'), *db)
    else:
        print('\n(SQL not run against a database: pass --db host:port:user:password with a throwaway server)')
    print(f'\nBuild OK. Test server: {full}')


if __name__ == '__main__':
    main()
