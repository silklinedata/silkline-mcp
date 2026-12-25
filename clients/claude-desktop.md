# Claude Desktop and claude.ai

Claude Desktop and claude.ai on the web share one setting: remote servers are added as a **custom connector** in your Claude account, not in `claude_desktop_config.json` (that file is for local servers).

1. Open **Customize**, then **Connectors**.
2. Click **+ Add**, then **Add custom connector**.
3. Name: `Silkline`. URL: `https://api.silklinedata.com/mcp/connect`. Continue and add it.
4. Claude opens a Silkline page. Sign in, check that the page names `claude.ai`, and allow it.

There is no key to copy: allowing it creates one API key for that connection. You can see it on the [API keys page](https://silklinedata.com/keys), and revoking it there cuts Claude off at the next call.

## With a key you made yourself

Use this when you want a key with its own daily spending cap. Same steps, with the URL `https://api.silklinedata.com/mcp`, authentication **No sign in**, and a request header `Authorization` with the value `Bearer slk_YOUR_KEY`.

If your version has no field for headers, put the key in the address and leave the headers empty:

```
https://api.silklinedata.com/mcp/slk_YOUR_KEY
```

That address is your key: do not share it or post a screenshot of it.

Team and Enterprise: an owner adds the connector under **Organization settings**, **Connectors**; members then connect to it under **Customize**, **Connectors**.

Not tested by us on Claude Desktop; the steps follow Claude's help centre as of 2026-11-23.
