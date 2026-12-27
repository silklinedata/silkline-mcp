# VS Code (GitHub Copilot)

## Copilot's own config (current format)

For every workspace, put this in `~/.copilot/mcp-config.json` (or `$COPILOT_HOME/mcp-config.json` if you set `COPILOT_HOME`). For one workspace, use `.mcp.json` at the workspace root.

```json
{
  "mcpServers": {
    "silkline": {
      "type": "http",
      "url": "https://api.silklinedata.com/mcp",
      "headers": {
        "Authorization": "Bearer ${SILKLINE_API_KEY}"
      }
    }
  }
}
```

Set `SILKLINE_API_KEY` in the environment VS Code runs in. Use the braced form `${SILKLINE_API_KEY}`; a bare `$SILKLINE_API_KEY` is read as plain text.

## Older editor-managed config: `.vscode/mcp.json`

VS Code still reads this format for now, but marks it as deprecated (removal is announced for February 2027). The key stays out of the file: VS Code asks for it, hidden, the first time the server starts.

```json
{
  "inputs": [
    { "type": "promptString", "id": "silkline-key", "description": "Silkline Data API key", "password": true }
  ],
  "servers": {
    "silkline": {
      "type": "http",
      "url": "https://api.silklinedata.com/mcp",
      "headers": { "Authorization": "Bearer ${input:silkline-key}" }
    }
  }
}
```

Not tested by us in VS Code; both formats follow VS Code's MCP configuration reference as of 2026-11-23.
