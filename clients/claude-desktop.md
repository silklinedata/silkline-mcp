# Claude Desktop and claude.ai

Claude Desktop and claude.ai on the web share one setting: remote servers are added as a **custom connector** in your Claude account, not in `claude_desktop_config.json` (that file is for local servers).

1. Open **Customize**, then **Connectors**.
2. Click **+ Add**, then **Add custom connector**.
3. Name: `Silkline`. URL: `https://api.silklinedata.com/mcp`. Click **Continue**.
4. Authentication: **No sign in**.
5. Request headers: add `Authorization` with the value `Bearer slk_YOUR_KEY`.
6. Click **Add**.

If you prefer not to use headers, enter the address with your key in it instead, and leave the headers empty:

```
https://api.silklinedata.com/mcp/slk_YOUR_KEY
```

That address is your key: do not share it or post a screenshot of it.

Team and Enterprise: an owner adds the connector under **Organization settings**, **Connectors**; members then connect to it under **Customize**, **Connectors**.

Not tested by us on Claude Desktop; the steps follow Claude's help centre as of 2026-11-23.
