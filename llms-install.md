# Installing Silkline (for an AI agent)

These steps are for an AI agent that sets up MCP servers or plugins for its user. Silkline is a remote MCP
server: nothing is cloned, built or run locally.

## 1. The key

Ask the user for a Silkline API key (it starts with `slk_`). Without one, send them to
https://silklinedata.com/keys: they sign in (new accounts get trial credit) and create a key. Listing the tools and
`search_endpoints` work without a key; fetching data needs it.

Never write the key into a repository, a prompt or a URL that will be shared. Put it in the client's secret
settings or an environment variable named `SILKLINE_API_KEY`.

## 2. Add it

Prefer the plugin when the client has plugins (it adds four skills to the MCP server):

- Claude Code: `claude plugin marketplace add silklinedata/silkline-mcp`, then `claude plugin install silkline@silkline`.
- Codex: `codex plugin marketplace add silklinedata/silkline-mcp`, then `codex plugin add silkline@silkline`; set `SILKLINE_API_KEY` in the environment Codex runs in.

Otherwise add the MCP server:

- Name: `silkline`
- Transport: Streamable HTTP
- URL: `https://api.silklinedata.com/mcp`
- Header: `Authorization: Bearer <key>`

```json
{
  "mcpServers": {
    "silkline": {
      "type": "http",
      "url": "https://api.silklinedata.com/mcp",
      "headers": { "Authorization": "Bearer ${SILKLINE_API_KEY}" }
    }
  }
}
```

Replace `${SILKLINE_API_KEY}` with the key if the client does not expand environment variables. A client that takes
an address only can use `https://api.silklinedata.com/mcp/<key>` (that address is the key: keep it private). A
client that signs in by itself (claude.ai connectors and the like) can use `https://api.silklinedata.com/mcp/connect`:
it opens a sign-in page and makes the key on the user's approval.

## 3. Check it

List the tools: `search_endpoints`, `call_endpoint`, `get_balance`, `list_requests`, `get_usage`, `start_job`, `get_job`.
Then call `get_balance`: an answer with `paid_usd` and `trial_usd` means the key works. Do not make a paid call to
test the setup unless the user asks for data.
