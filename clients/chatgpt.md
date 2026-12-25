# ChatGPT

ChatGPT on the web takes a remote MCP server by its address. Use the address that signs you in, so there is no key to copy:

```
https://api.silklinedata.com/mcp/connect
```

1. Open **Plugins**, click **+**, then **Add custom MCP server**.
2. Name: `Silkline`. Server URL: the address above.
3. Authentication: **OAuth**. Accept the warning and create it.
4. ChatGPT opens a Silkline page. Sign in, check that the page names `chatgpt.com`, and allow it.

Allowing it creates one API key for that connection. You can see it on the [API keys page](https://silklinedata.com/keys), and revoking it there cuts ChatGPT off at the next call. Calls are paid from your balance, per record.

If your account has no OAuth option, choose **No authentication** and use `https://api.silklinedata.com/mcp/slk_YOUR_KEY` instead. That address is your key: do not share it or post a screenshot of it.

Then ask: *"Find 10 Douyin videos about camping, then read 100 comments on the most liked one."*

Which ChatGPT plans can add a custom server, and what the menus are called, is up to OpenAI and changes. We checked on 2026-12-25 that the address asks for a sign-in the way the MCP specification describes; we have not clicked through the ChatGPT menus above ourselves.
