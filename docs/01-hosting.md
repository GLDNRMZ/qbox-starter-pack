# 1. Where to run your server

Your server runs on a computer that stays on while people play. You have two options.

## Option A: rent a server (recommended)

A VPS or dedicated server from a hosting company. It stays online when your PC is off, has a fast connection, and players connect to its IP address directly.

**What to rent for this pack (up to about 32 players):**

| | Minimum | Better |
|---|---|---|
| CPU | 4 cores | 6+ cores with high clock speed |
| RAM | 8 GB | 16 GB |
| Storage | 50 GB SSD | 100 GB NVMe SSD |
| OS | Windows Server 2019+ or Ubuntu 22.04+ | Same |

FiveM servers mostly use one CPU core heavily, so a fast core matters more than many slow ones. If you are new to Linux, pick Windows: every step in these guides works the same, and you get a desktop to work on.

**Ports to open** in the host's firewall panel:

| Port | Protocol | What for |
|---|---|---|
| 30120 | TCP **and** UDP | Players connecting to the game server |
| 40120 | TCP | txAdmin's web panel. Only open it to your own IP if you can. |

## Option B: your own PC

Fine for testing or a small server with friends. It is only online while your PC is on, and it shares your home internet.

You will need to **forward port 30120 (TCP and UDP)** on your router to your PC. Search for "port forwarding" plus your router's brand for instructions. Also allow FXServer through Windows Firewall when Windows asks.

## Install the server software (FXServer)

**Windows**
1. Download the latest **recommended** server build from <https://runtime.fivem.net/artifacts/fivem/build_server_windows/master/>.
2. Make a folder such as `C:\FXServer\server` and extract the download into it.
3. Run `FXServer.exe`. A console opens and txAdmin starts. Keep this window open.

**Linux**
1. Download the latest **recommended** `fx.tar.xz` from <https://runtime.fivem.net/artifacts/fivem/build_proot_linux/master/>.
2. Extract it: `mkdir -p ~/FXServer/server && tar xf fx.tar.xz -C ~/FXServer/server`
3. Run `~/FXServer/server/run.sh`. Use `screen` or `tmux` so it keeps running after you log out.

## Install a database (MariaDB)

The server saves characters, items, vehicles and everything else in a MySQL-compatible database. MariaDB is free and recommended.

**Windows:** download MariaDB from <https://mariadb.org/download/> and install it. When it asks, set a **root password** and write it down. Keep the default port 3306.

**Linux (Ubuntu):**
```bash
sudo apt update && sudo apt install mariadb-server
sudo mysql_secure_installation
```

Then create a user for the server (replace the password):
```sql
CREATE USER 'fivem'@'localhost' IDENTIFIED BY 'choose-a-strong-password';
GRANT ALL PRIVILEGES ON *.* TO 'fivem'@'localhost';
FLUSH PRIVILEGES;
```

On Windows you can use the root user instead. txAdmin asks for these details during install and creates the database for you.

Next: [2. Get a license key](02-license-key.md)
