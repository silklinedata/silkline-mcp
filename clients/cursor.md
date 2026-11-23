# Cursor

Put this in `~/.cursor/mcp.json` (every project) or `.cursor/mcp.json` in your project (this project only):

```json
{
  "mcpServers": {
    "silkline": {
      "url": "https://api.silklinedata.com/mcp",
      "headers": {
        "Authorization": "Bearer ${env:SILKLINE_API_KEY}"
      }
    }
  }
}
```

`${env:SILKLINE_API_KEY}` is read from the environment Cursor runs in. If Cursor does not see the variable, replace it with your key (`Bearer slk_YOUR_KEY`), and keep that file out of version control.

Not tested by us in Cursor; the format follows Cursor's MCP documentation as of 2026-11-23.
