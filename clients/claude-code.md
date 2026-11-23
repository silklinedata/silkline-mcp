# Claude Code

Tested on 2026-11-23 with Claude Code 2.1.330: `claude mcp list` showed `silkline: https://api.silklinedata.com/mcp (HTTP) - ✔ Connected`.

## One command

Put your key in an environment variable first, so it stays out of your shell history:

```bash
export SILKLINE_API_KEY=slk_YOUR_KEY   # or load it from your secret manager
claude mcp add --transport http silkline https://api.silklinedata.com/mcp \
  --header "Authorization: Bearer $SILKLINE_API_KEY"
```

This adds the server for the current project only (Claude Code's default, stored in `~/.claude.json`). Add `--scope user` before `silkline` to have it in every project.

Then type `/mcp` in Claude Code to see `silkline` connected.

## Or share it with your team: `.mcp.json`

Put this in `.mcp.json` at the root of your project. Each person sets `SILKLINE_API_KEY` in their own environment; the file holds no key and is safe to commit.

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
