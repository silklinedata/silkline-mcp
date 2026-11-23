# Gemini CLI

```bash
export SILKLINE_API_KEY=slk_YOUR_KEY
gemini mcp add --transport http --header "Authorization: Bearer $SILKLINE_API_KEY" silkline https://api.silklinedata.com/mcp
```

By default this writes to the project's `.gemini/settings.json`; add `--scope user` to write to `~/.gemini/settings.json` instead. Your shell puts the key into the file, so keep a project `.gemini/settings.json` out of version control.

Or edit the settings file yourself. Streamable HTTP servers use `httpUrl` (`url` is for the older SSE transport):

```json
{
  "mcpServers": {
    "silkline": {
      "httpUrl": "https://api.silklinedata.com/mcp",
      "headers": {
        "Authorization": "Bearer slk_YOUR_KEY"
      }
    }
  }
}
```

Not tested by us in Gemini CLI; the format follows the Gemini CLI MCP documentation as of 2026-11-23.
