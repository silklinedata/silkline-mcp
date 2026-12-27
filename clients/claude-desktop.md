# Claude Desktop and claude.ai

Claude Desktop and claude.ai on the web share one setting: remote servers are added as a **custom connector** in your Claude account, not in `claude_desktop_config.json` (that file is for local servers).

1. Open **Plugins** in the sidebar.
2. Click **Add**, then **Add custom connector**.
3. Server URL: `https://api.silklinedata.com/mcp/connect`. Click **Continue**: Claude fills in the name and finds **OAuth** itself. Click **Add**.
4. Claude opens a Silkline Data page. Sign in, check that the page names `claude.ai`, and allow it.

There is no key to copy: allowing it creates one API key for that connection. You can see it on the [API keys page](https://silklinedata.com/keys), and revoking it there cuts Claude off at the next call.

## With a key you made yourself

Use this when you want a key with its own daily spending cap. Same steps, with the URL `https://api.silklinedata.com/mcp`, and under **Add extra header** a header `Authorization` with the value `Bearer slk_YOUR_KEY`.

Team and Enterprise: an owner adds the connector under **Organization settings**, **Connectors**; members then connect to it under **Customize**, **Connectors**.

Signed in and fetched records on claude.ai on 2026-12-25; not tested by us in the Claude Desktop app, which shares the setting.
