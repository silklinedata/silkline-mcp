# Codex

Codex (the CLI, the desktop app and the IDE extension share this) reads MCP servers from `~/.codex/config.toml`, or from `.codex/config.toml` in a trusted project. Add:

```toml
[mcp_servers.silkline]
url = "https://api.silklinedata.com/mcp"
bearer_token_env_var = "SILKLINE_API_KEY"
```

Codex sends `Authorization: Bearer <value of SILKLINE_API_KEY>`. Set the variable in the environment Codex runs in:

```bash
export SILKLINE_API_KEY=slk_YOUR_KEY
```

Not tested by us in Codex; the format follows the Codex MCP documentation as of 2026-11-23.
