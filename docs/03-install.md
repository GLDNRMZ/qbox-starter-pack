# 3. Install the pack with txAdmin

txAdmin is the web panel that comes with FXServer. It installs the pack for you.

## First start of txAdmin

1. Start FXServer (`FXServer.exe` on Windows, `run.sh` on Linux).
2. The console shows a link like `http://localhost:40120` and a **PIN**. Open the link in your browser. On a rented server, use `http://YOUR-SERVER-IP:40120`.
3. Enter the PIN, link your **Cfx.re account**, and choose a **backup password**.

## Deploy the pack

1. When txAdmin asks how to set up your server, choose **Popular Recipes** > **Remote URL Template** (the wording can differ between versions; you want the option that takes a URL).
2. Paste the recipe URL:

   ```
   https://raw.githubusercontent.com/GLDNRMZ/qbox-starter-pack/0.1.13/recipe.yaml
   ```

3. Choose where to put the server files (the default is fine) and continue.
4. txAdmin shows the recipe's name and description. Continue.
5. Fill in:
   - **License key**: the key from step 2.
   - **Database**: host `localhost`, port `3306`, the username and password you set up, and a database name (for example `qbox`). txAdmin creates it.
   - Leave "delete database if it exists" **off** unless you are reinstalling over a test install.
6. Click **Run Recipe**.

txAdmin now downloads about 140 resources and sets up the database. **This takes a few minutes.** Each line in the log is one step. If it stops with an error, see [troubleshooting](troubleshooting.md#the-install-fails).

7. When it finishes, txAdmin shows your `server.cfg`. You don't need to change anything here; your own settings go in `pack.cfg` later. Save and **start the server**.

The first start takes a while: resources create their database tables, and the game assets are prepared. Wait until the console settles and txAdmin shows the server as **Online**.

## Join

Open FiveM, press **F8** to open the console and type:

```
connect localhost
```

On a rented server or for other players, use `connect YOUR-SERVER-IP`. Once you have set up your listing on the Cfx.re portal, the server also shows in the server list.

Next: [4. First steps](04-first-steps.md)
