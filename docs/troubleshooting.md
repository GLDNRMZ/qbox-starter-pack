# Troubleshooting

## The install fails

txAdmin shows which task failed and why.

| Error mentions | What to do |
|---|---|
| `download_file` with a timeout or 5xx error | GitHub was slow or briefly down. Click **Run Recipe** again; downloads already done are redone, which is fine. |
| `connect_database` / `ECONNREFUSED` / `Access denied` | MariaDB isn't running, or the username/password/port is wrong. Check you can log in with the same details (e.g. HeidiSQL on Windows). |
| `query_database` with `already exists` | You are installing into a database that already has tables. Use a new database name, or tick "delete database if it exists" (this wipes it). |
| `move_path` / `ENOENT` | A resource changed its download layout. Report it on the pack's issues page with the full error. |
| `EPERM` / `EACCES` | txAdmin can't write to the folder. Pick a folder your user owns (not `C:\Program Files`). |

## The server starts but something is red in the console

Read the **first** error, not the last. One missing resource causes a chain of errors after it.

| Message | Meaning |
|---|---|
| `Couldn't find resource X` | A folder is missing or was renamed. Check `resources/[folder]/X` exists. |
| `Resource X has a dependency on Y` | Y failed to start. Fix Y's error first. |
| `No such export ... in resource qbx_idcard` | Check `resources/[pack]/qbx_idcard` exists and `ensure [pack]` is in `server.cfg`. |
| `bl_bridge` errors about `ox_core` | `pack.cfg` isn't loaded. `server.cfg` needs the line `exec pack.cfg`. |
| `oxmysql` connection errors | The `mysql_connection_string` in `server.cfg` is wrong. txAdmin wrote it during install; check the password. |
| A version check warning ("a newer version is available") | Safe to ignore. The pack pins versions that were tested together. |
| `No such export RegisterShop in resource ox_inventory` | ox_inventory was still starting when another resource called it. This can happen on a very slow first start. Restart the server; if it keeps happening, report it with your log. |
| `Argument count mismatch` or `No such command ...` right at startup | A `.cfg` line is broken: usually a `set` with nothing in the quotes, or a semicolon somewhere in the line. |
| Lots of `took 500ms to execute a query` lines on the first start | Normal: resources are creating their database tables. They stop after the first start. |
| `Could not find gameName value in vehicles.meta for vehicle model ...` (F8) | The server enforces an older game build than some cars in Qbox's vehicle list need. The pack enforces build 3570 (Money Fronts), which covers every car Qbox lists; if you lowered `sv_enforceGameBuild` in `server.cfg`, the newer cars are just unavailable. |
| `Server list query returned an error: Cfx failed to reach the server at <ip>:30120` | The internet cannot reach your server, so other players cannot join (you still can from the same PC). Forward port 30120, TCP **and** UDP, on your router to this PC, and allow FXServer through Windows Firewall. See [hosting](01-hosting.md). Some home internet (CGNAT) cannot be forwarded at all; ask your provider for a public IP or use a hosting company. |
| `/car` fails with `vehicle plate never set` | The car model does not exist in the game build the server enforces, or the name is misspelled. Check the spawn name, and keep `sv_enforceGameBuild` at 3570 or higher for the newest cars. |
| `Invalid I/O parameter pairing: <PAD_DIGITALBUTTON, ...>` (F8) | Harmless. A resource registered a controller key FiveM doesn't recognise. |

## In game

| Problem | Fix |
|---|---|
| Item shows a question mark / no picture | Its image is missing from `resources/[ox]/ox_inventory/web/images`. Add a PNG with the item's name. |
| "Item does not exist" when a script gives an item | The item is missing from `ox_inventory/data/items.lua`. Add it, then restart ox_inventory. |
| ID card shows no photo | Use the card once; bl_idcard fills it in on first use. Admins can retake it with `/idcardphoto`. |
| Phone camera doesn't save photos | Set `sd_fivemanage_key` in `pack.cfg`. See [optional keys](05-optional-keys.md). |
| F1 does nothing | You need a phone item in your inventory. New characters get a black phone; more are sold at the Digital Den. |
| Can't open the MDT | You must be police and on duty. The key is **F11**. |
| Interiors missing (car meet, apartments) | `bob74_ipl` (in `resources/[other]`) must be running (`ensure [other]`). |

## Getting more help

- Each resource folder has a `PACK_README.md` with what it needs and where its creator gives support.
- Problems with a resource itself go to its creator (GitHub issues or their Discord).
- Problems with how the pack set something up go to the pack's issues page on GitHub. Include the full console error and what you were doing.
