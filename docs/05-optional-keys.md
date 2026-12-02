# 5. Optional keys

The server runs without any of these. Each one switches on an extra feature. They all go in `pack.cfg` (first section), then restart the server.

## Phone photos, videos and voice memos (Fivemanage)

Without this key the phone works, but the Camera, Photos and Voice Memos apps cannot save anything.

1. Make a free account at <https://fivemanage.com>.
2. Open the **Tokens** tab, click **Create Token** and choose the type **Media**.
3. In `pack.cfg`, find the line `# set sd_fivemanage_key "your-token"`, remove the `#` at the start, and put your token between the quotes:
   ```
   set sd_fivemanage_key "paste-your-token-here"
   ```

sd-phone can also upload to the Qbox CDN or FiveMesh instead. See the phone's install docs: <https://docs.samueldev.shop/resources/phone/installation>.

## Phone video calls across networks (Cloudflare TURN)

Video calls work between players on the same network without this. For everyone else, the phone needs a TURN relay. Cloudflare's is free:

1. In the Cloudflare dashboard, open **Calls / Realtime > TURN** and create a TURN key.
2. In `pack.cfg`, remove the `#` from these lines and fill them in:
   ```
   set sd_cf_turn_token_id "your-turn-key-id"
   set sd_cf_turn_api_token "your-api-token"
   ```

Full steps: <https://docs.samueldev.shop/resources/phone/installation> (step 5).

## Logs (ox_lib logger)

Many resources (ox_inventory, the claw machines, buyers, openables) can log what players do, for example item transfers and sales. Choose a service supported by ox_lib (Fivemanage, Datadog, Grafana Loki) and follow <https://overextended.dev/ox_lib/Modules/Logger/Server>. With Fivemanage:

```
set ox:logger "fivemanage"
set fivemanage:key "your-logs-token"
```

## Steam identifiers

Only needed if you want players' Steam IDs (for example for bans or whitelists by Steam). Get a key at <https://steamcommunity.com/dev/apikey> and set `steam_webApiKey` in `pack.cfg`.

## Discord link

`qbx:discordLink` in `pack.cfg`: shown by Qbox where it points players to your community.

Next: [6. Making it yours](06-making-it-yours.md)
