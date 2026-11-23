# Other clients

| | |
|---|---|
| Address | `https://api.silklinedata.com/mcp` |
| Transport | Streamable HTTP (POST only; no sessions, no server-sent stream) |
| Authentication | Header `Authorization: Bearer slk_YOUR_KEY` |
| Address with the key in it, for clients without headers | `https://api.silklinedata.com/mcp/slk_YOUR_KEY` |
| One tool per endpoint for some platforms | add `?platforms=xiaohongshu,douyin` (at most 80 tools) |

Most clients that speak Streamable HTTP take a block like this:

```json
{
  "mcpServers": {
    "silkline": {
      "type": "http",
      "url": "https://api.silklinedata.com/mcp",
      "headers": {
        "Authorization": "Bearer slk_YOUR_KEY"
      }
    }
  }
}
```

Listing the tools and `search_endpoints` work without a key, so you can check the connection before adding one.
