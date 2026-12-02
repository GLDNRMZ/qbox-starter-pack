# Maintaining the pack

How the recipe is built, tested and released. For people working on the pack itself, not server owners.

## Layout

| Path | What it is |
|---|---|
| `pack.json` | Every resource: repo, folder, and install details (SQL to import, image folder, branch, what it replaces). **Edit this to add or remove a resource.** |
| `pack.lock.json` | The exact version of every resource (commit, release tag, zip layout). Generated; don't edit by hand. |
| `recipe.yaml` | The txAdmin recipe. Generated from the two files above; don't edit by hand. |
| `server/` | `server.cfg`, `pack.cfg` and the other cfg files and logo the recipe installs. |
| `overrides/resources/` | Files copied over the installed resources, same paths. Hand-written configs plus generated files (items, weapons, jobs, patched configs). |
| `pack-resources/` | Resources written for the pack (the `qbx_idcard` shim and the `pack_fuelstate` fuel bridge). Installed to `resources/[pack]`. |
| `sql/pack.sql` | SQL the pack runs after all resources' own SQL. Generated. |
| `docs/` | Guides, plus `docs/resources/*.md` (generated) installed as each resource's `PACK_README.md`. |
| `tools/` | The build scripts. |

## Tools

Python 3.10+ and Node 18+. Run `npm install` once in `tools/`.

| Script | Does |
|---|---|
| `resolve.py` | Pins each resource: default-branch commit and latest release (with zip assets). `--refresh` re-pins everything, `--only a,b` re-pins some. Uses `git ls-remote` and github.com pages, never the rate-limited API. |
| `build.py <work_dir>` | The whole build and verification: probe zip layouts, generate the recipe, install a pristine server, build generated overrides from it, install the full server, syntax-check Lua, run the audit. |
| `gen_recipe.py` | Writes `recipe.yaml`. Downloads go through codeload.github.com and release assets: txAdmin's `download_github` uses api.github.com, which allows 60 requests an hour per IP, too few for this pack. |
| `run_recipe.py` | Runs `recipe.yaml` locally the way txAdmin does (database steps are collected, not run). `--pristine` skips the overrides. |
| `build_items.py` | Builds `items.lua` (Qbox base + each creator's published definitions, listed in `item_sources.json`, + `items_extra.lua`) and `weapons.lua`. |
| `build_jobs.py` | Builds `jobs.lua` from qbx_core's + `jobs_extra.lua`. |
| `build_configs.py` | Applies `config_patches.py` (exact search/replace edits to creators' configs). A search that no longer matches fails the build. |
| `build_sql.py` | Builds `sql/pack.sql`. |
| `audit.py` | Static checks: missing dependencies, unbuilt UIs, SQL never imported, items/jobs used but not defined. |
| `test_sql.mjs` | Runs every SQL import, in recipe order, against a real MySQL/MariaDB with the same driver and settings as txAdmin. Run by `build.py --db host:port:user:password`. **Use a throwaway server**: it drops and recreates the `qbox_pack_sqltest` database. SQL written for the `mysql` command-line client (`DELIMITER`) fails here just as it does in txAdmin; mark the resource `"sqlFix": true` in `pack.json`. |
| `check_lua.mjs` | Lua syntax check (luaparse). |
| `facts.py`, `gen_docs.py` | Extract facts from the installed resources and generate `docs/resources/*.md`, `INDEX.md` and `CREDITS.md`. Text comes from `resource_docs.py`. |

## Updating resource versions

```bash
python tools/resolve.py --refresh          # or --only name1,name2
python tools/build.py ../work --db 127.0.0.1:3399:root:   # must end with "Build OK"
python tools/facts.py ../work/server
python tools/gen_docs.py
```

Then read the audit output, review the diff of `pack.lock.json` and the generated files, and **play-test** (see `PLAYTEST.md`). Creators' configs can change between versions; a patch that no longer applies fails the build on purpose. Hand-written overrides (`overrides/` files not marked "Built by tools/...") need checking by hand against the new version.

## Adding a resource

1. Add a line to `pack.json` (`id`, `repo`, `folder`, plus `sql`, `images`, `branch` as needed).
2. `python tools/resolve.py` pins it.
3. If it needs items: add its source to `tools/item_sources.json` (or `items_extra.lua`). Jobs: `jobs_extra.lua`.
4. Write its entry in `tools/resource_docs.py`.
5. Build, generate docs, play-test.

## Releasing

The recipe downloads the pack's own files from the git tag named in `pack.json` (`packTag`). To release:

1. Set `version` and `packTag` in `pack.json` (e.g. `0.2.0`, no leading `v`), run the build and docs, and commit.
2. Tag that commit with the same name and push the tag: `git tag 0.2.0 && git push origin 0.2.0`.
3. Update the recipe URL in `README.md` and `docs/03-install.md` to the new tag.

The URL users paste points at the tag (`.../qbox-starter-pack/0.2.0/recipe.yaml`), so a release never changes under people who already installed it.
