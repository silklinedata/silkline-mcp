# Silkline Data MCP

[![mcptry](https://mcptry.com/badge/com.silklinedata/silkline)](https://mcptry.com/servers/com.silklinedata/silkline)

**Data is no longer your AI's limit.**

300+ live data sources for your agent — one API, one MCP, paid per record.

![Ten records from ten platforms are lifted out of a wall of page text and land as JSON, each under the endpoint it came from](assets/silkline-mcp.gif)

Ask Claude, Cursor or any MCP client for Xiaohongshu notes, Douyin comments, Weibo hot searches or Taobao products, and it fetches them live, as clean JSON, while you watch. One hosted server, **300+ endpoints across 35 platforms**, and skills that teach your agent to pick the endpoint, cap the spend and hand you a table. Pay per record. No subscription, nothing to install.

```bash
claude plugin marketplace add silklinedata/silkline-mcp
claude plugin install silkline@silkline
```

Claude Code asks for your API key once. That is the whole setup. A new account gets $0.10 of trial balance for 30 days, no card needed (some connect a GitHub account first, or get it with the first top-up).

[Get a key](https://silklinedata.com/keys) · [Every endpoint](ENDPOINTS.md) · [Other clients](#connect-in-a-minute) · [Pricing](https://silklinedata.com/pricing)

---

## Why people plug it in

| Without it | With it |
|---|---|
| A scraper per platform, each with its own login, layout and breakage | One address and one key for all 35 platforms |
| Your agent guesses which data exists | `search_endpoints` tells it, with parameters and the price per record |
| Surprise bills | Every answer says what that call cost and what is left |

- **Your context stays small.** Seven tools, not 300+. The agent searches the catalog, then calls what it found.
- **Searching is free and needs no key.** Connect, list the tools and browse every endpoint before you spend anything.
- **Honest billing.** You pay per record returned. Errors and timeouts on our side are not charged.

## Install

### As a plugin (MCP server plus four skills)

| Client | Commands |
|---|---|
| Claude Code | `claude plugin marketplace add silklinedata/silkline-mcp`, then `claude plugin install silkline@silkline`. It asks for the key. |
| Codex | `codex plugin marketplace add silklinedata/silkline-mcp`, then `codex plugin add silkline@silkline`, and `export SILKLINE_API_KEY=slk_...` where Codex runs. |
| Cursor | The plugin manifest is in [`.cursor-plugin/`](.cursor-plugin/). Until it is listed in Cursor's marketplace, connect the plain MCP server: [clients/cursor.md](clients/cursor.md). |

The plugin is the folder [`plugin/`](plugin/): one manifest per client, the MCP connection and the skills.

### One click

[![Add to Cursor](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/install-mcp?name=silkline&config=eyJ1cmwiOiJodHRwczovL2FwaS5zaWxrbGluZWRhdGEuY29tL21jcCIsImhlYWRlcnMiOnsiQXV0aG9yaXphdGlvbiI6IkJlYXJlciAke2VudjpTSUxLTElORV9BUElfS0VZfSJ9fQ%3D%3D) [![Add to VS Code](https://img.shields.io/badge/VS_Code-Add_MCP_server-0A0A0B?style=for-the-badge)](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522silkline%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fapi.silklinedata.com%252Fmcp%2522%252C%2522headers%2522%253A%257B%2522Authorization%2522%253A%2522Bearer%2520slk_YOUR_KEY%2522%257D%257D)

The Cursor button reads your key from the environment variable `SILKLINE_API_KEY`. The VS Code button opens the server's settings with `slk_YOUR_KEY` in the header: put your key there before you save.

### As a plain MCP server

1. Sign in at [silklinedata.com](https://silklinedata.com) and create an API key on the [API keys page](https://silklinedata.com/keys).
2. Add the server to your client. The address is `https://api.silklinedata.com/mcp` (Streamable HTTP), and the key goes in the header `Authorization: Bearer slk_...`.
3. Ask in plain words: *"Find 20 Xiaohongshu notes about coffee from this month and summarise what people complain about."*

| Client | How |
|---|---|
| Claude Code | `claude mcp add --transport http silkline https://api.silklinedata.com/mcp --header "Authorization: Bearer $SILKLINE_API_KEY"`. Details: [clients/claude-code.md](clients/claude-code.md) |
| Claude Desktop and claude.ai | Custom connector `https://api.silklinedata.com/mcp/connect`: it signs you in and makes the key itself. [clients/claude-desktop.md](clients/claude-desktop.md) |
| ChatGPT | Custom MCP server `https://api.silklinedata.com/mcp/connect`, authentication OAuth: it signs you in and makes the key itself. [clients/chatgpt.md](clients/chatgpt.md) |
| Cursor | `~/.cursor/mcp.json`: [clients/cursor.md](clients/cursor.md) |
| VS Code (GitHub Copilot) | `.mcp.json` or `~/.copilot/mcp-config.json`: [clients/vscode.md](clients/vscode.md) |
| Codex | `~/.codex/config.toml`: [clients/codex.md](clients/codex.md) |
| Gemini CLI | One command: [clients/gemini-cli.md](clients/gemini-cli.md) |
| Anything else that speaks Streamable HTTP | [clients/other.md](clients/other.md) |

Want your agent to set it up? Point it at [llms-install.md](llms-install.md).

A client that takes only an address and no headers uses `https://api.silklinedata.com/mcp/connect`, which signs you in. Keep the key itself out of any address: addresses end up in histories, logs and screenshots. If a key leaks, revoke it on the API keys page and create another.

## The tools

| Tool | What it does | Key | Cost |
|---|---|---|---|
| `search_endpoints` | Finds endpoints by keywords (English or Chinese) and platform. Each result has the endpoint id, what it returns (`returns`: the fields of a record), the price per record and its parameters. With no arguments it lists every platform. | not needed | free |
| `call_endpoint` | Fetches live public data from one endpoint. Takes `endpoint`, `params`, `limit` (1 to 100, default 10) and `cursor` for the next page. | needed | per record returned |
| `start_job`, `get_job` | For more than 100 records in one go: a background job whose `limit` is also its spending cap; follow it and read its records with `get_job`. | needed | per record delivered |
| `list_requests` | Your calls, newest first, or one by its `request_id`: endpoint, parameters, records, what it cost and why it failed. | needed | free |
| `get_usage` | Your spending per day and endpoint. | needed | free |
| `get_balance` | Your balance (paid, trial credit, held by running calls) and the page to add funds. | needed | free |

## The skills

| Skill | Use it for |
|---|---|
| [`silkline-find-endpoint`](plugin/skills/silkline-find-endpoint/SKILL.md) | Asks what you need when it is vague, names one to three endpoints with their price, tries one small call before fetching more. |
| [`silkline-export-table`](plugin/skills/silkline-export-table/SKILL.md) | Hundreds or thousands of records to CSV or JSON: agrees a spending cap first, pages or runs a job, removes duplicates, checks the file. |
| [`silkline-cross-platform`](plugin/skills/silkline-cross-platform/SKILL.md) | One keyword or brand on Xiaohongshu, Douyin and Weibo side by side. |
| [`silkline-spend`](plugin/skills/silkline-spend/SKILL.md) | What a call cost, why it came back empty, what you spent today, your balance. |

### What a session looks like

Real answers from 2026-12-09, shortened. The agent searches first, which is free:

```jsonc
// search_endpoints { "query": "xiaohongshu notes search", "limit": 1 }
{
  "endpoints": [
    {
      "endpoint": "xiaohongshu/search",
      "platform": "Xiaohongshu (RedNote)",
      "title": "Search notes by keyword",
      "summary": "Send a keyword; get matching notes with title, description, author, likes, collects, comments, shares, cover and link.",
      "price_usd": { "result": "0.001200" },
      "min_per_page_usd": "0.015000",
      "pageable": true,
      "params": [
        { "name": "keyword", "type": "string", "required": true, "description": "Search keyword. Chinese keywords return the best results." }
      ],
      "example_params": { "keyword": "护肤" },
      "returns": ["type", "noteId", "url", "title", "description", "publishedAt", "likes", "collects", "comments", "shares", "coverUrl", "hashtags"]
      // … 13 more fields
    }
  ],
  "matched": 106
}
```

Then it calls the endpoint it picked, and the answer says what it cost:

```jsonc
// call_endpoint { "endpoint": "xiaohongshu/search", "params": { "keyword": "圣诞礼物" }, "limit": 10 }
{
  "meta": { "request_id": "req_…", "charged_usd": "0.015000", "balance_usd": "10.752240", "items": 10 },
  "cursor": "…",
  "data": [
    {
      "type": "note",
      "noteId": "6ae8b53600000000340340c0",
      "url": "https://www.xiaohongshu.com/explore/6ae8b53600000000340340c0",
      "title": "圣诞节有没有小众一点的礼物",
      "publishedAt": "2026-11-02T16:07:18Z",
      "likes": 1013,
      "collects": 449,
      "comments": 1502,
      "shares": 91
      // … description, author, cover and images
    }
    // … 9 more
  ]
}
```

`meta.charged_usd` is what that call was charged and `meta.balance_usd` what is left. Send the `cursor` back, with the same params, for the next records.

Some endpoints run as a background job, and so does anything over 100 records. The job's `limit` is its spending cap:

```jsonc
// start_job { "endpoint": "jd/reviews", "params": { "items": ["100008348542"] }, "limit": 10 }
{ "id": "job_01M9CVK3FTZ1X537MZRFF14JGD", "status": "queued", "limit": 10, "reserved_usd": "0.140000" }

// get_job { "job_id": "job_01M9CVK3FTZ1X537MZRFF14JGD" }, ten seconds later
{ "status": "succeeded", "items": 10, "charged_usd": "0.100000", "expires_at": "2026-12-16T07:34:32.949Z" }

// get_job { "job_id": "job_01M9CVK3FTZ1X537MZRFF14JGD", "action": "results" }
{
  "data": [
    {
      "type": "review",
      "productId": "100008348542",
      "text": "屏幕音效：看着舒适不疲劳，买之前还担心通话声音会不会很小，实际使用声音挺大的…",
      "score": 5,
      "reviewedAt": "2023-10-12T00:08:15Z",
      "skuColor": "黑色",
      "skuSize": "128GB",
      "imageCount": 1,
      "goodRate": 96,
      "reviewTotalText": "200万+"
      // … images, follow-up review and the shop's reply
    }
    // … 9 more
  ]
}
```

### One tool per endpoint, if you prefer

If you use one or two platforms and want each of their endpoints as its own tool, add `?platforms=` to the address, for example `https://api.silklinedata.com/mcp?platforms=xiaohongshu,douyin`. Platform ids are in the search results; at most 80 tools.

## Platforms

**Chinese social and content:** Xiaohongshu (RedNote), Douyin, Weibo, Zhihu, Bilibili, WeChat, Kuaishou, Douban, Toutiao, Youku

**Creators and analytics:** Douyin Analytics, Xingtu (Douyin), Pugongying (Xiaohongshu), Huahuo, WeChat Index

**E-commerce:** Taobao, JD.com, 1688, Xianyu, Douyin Shop, TikTok Shop, AliExpress, Amazon

**Global:** TikTok, TikTok LIVE, TikTok Creative Center, Instagram, YouTube, Reddit, Threads, Lemon8, Telegram, X (Twitter), IMDb

**Search:** China web search

Posts, videos, comments, products, reviews, rankings and creator data. The full list with prices is in [ENDPOINTS.md](ENDPOINTS.md); the live list is whatever `search_endpoints` returns.

## An MCP server for Xiaohongshu and Douyin

One hosted server covers both, so an assistant such as Claude, Cursor or Codex can search live Xiaohongshu notes and Douyin videos while you talk to it. You need a Silkline Data API key; you do not need a Xiaohongshu or Douyin account, a QR scan or anything installed. It reads public data only: it does not post, like or comment. To publish to your own account, use a tool made for that.

Add `platforms` to the address and, besides the seven general tools, the agent gets one tool per endpoint for these two:

```bash
claude mcp add --transport http silkline \
  "https://api.silklinedata.com/mcp?platforms=xiaohongshu,douyin" \
  --header "Authorization: Bearer $SILKLINE_API_KEY"
```

| Ask | Endpoints used | Cost |
|---|---|---|
| "Find 20 Xiaohongshu notes about camping" | `xiaohongshu/search`, 1 page of 20 | $0.016 |
| "Read the 5 best in full" | `xiaohongshu/note`, 5 notes | $0.06 |
| "What do people complain about in the comments?" (100 comments) | `xiaohongshu/comments`, 10 pages of 10 | $0.12 |
| "Find 10 Douyin videos on the same topic" | `douyin/search`, 1 page of 10 | $0.05 |
| "And 100 comments on the top one" | `douyin/comments`, 10 pages of 10 | $0.012 |

The whole conversation comes to $0.258. Worked out from the prices listed on 2027-01-02 for full pages; a page that returns fewer records costs the per-page minimum. The live prices are in [pricing.json](https://silklinedata.com/pricing.json).

You can check what is there before you have a key, because `search_endpoints` is free and open:

```bash
curl -X POST https://api.silklinedata.com/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"search_endpoints","arguments":{"query":"xiaohongshu search notes","limit":3}}}'
```

Setup for each client is on the [Xiaohongshu MCP page](https://silklinedata.com/xiaohongshu-mcp).

## Xiaohongshu notes and comments

Xiaohongshu's official API is for merchants (a store's products, stock, orders and after-sales); it does not hand out notes or comments. Four endpoints cover that, from search to full comment threads, over REST or the MCP tools above:

| Step | Endpoint | Send | Per 1,000 records | Minimum per page | Records per page |
|---|---|---|---|---|---|
| Find notes | `/v1/xiaohongshu/search` | `keyword` | $0.80 | $0.010 | 20 |
| Read a note in full | `/v1/xiaohongshu/note` | `notes` (links or IDs) | $0.012 per note | $0.012 | 1 |
| Comments | `/v1/xiaohongshu/comments` | `notes`, optional `includeReplies` | $1.20 | $0.008 | 10 |
| Comments with every reply | `/v1/xiaohongshu/replies` | `notes` | $1.50 | $0.008 | 9 (one page) |

Prices as listed on 2027-01-02; the live ones are in [pricing.json](https://silklinedata.com/pricing.json). A note link works as well as its 24-character ID, and so does an `xhslink.com` share link.

```bash
curl https://api.silklinedata.com/v1/xiaohongshu/comments \
  -H "Authorization: Bearer $SILKLINE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"notes": ["6a9effd100000000260140a4"], "limit": 10}'
```

Each comment comes back as one record (`commentId`, `parentCommentId`, `noteId`, `text`, `likes`, `replyCount`, `publishedAt` and the commenter's public profile), and `cursor` fetches the next page. A stored real answer, free to run, is on the [endpoint page](https://silklinedata.com/endpoints/xiaohongshu/comments).

## Douyin videos, comments and creators

Douyin's official API reads data only for users who log in to your app and authorise it, and its keyword search is a special permission limited to terms tied to your own business that returns only the last day's videos ([details](https://silklinedata.com/platforms/douyin)). These endpoints take any public video, comment thread or creator, per record, over REST or the MCP tools above:

| Step | Endpoint | Send | Price | Minimum per page | Records per page |
|---|---|---|---|---|---|
| Find videos | `/v1/douyin/search` | `keyword` | $5.00 per 1,000 | $0.03 | 10 |
| One video in full | `/v1/douyin/video` | `videos` (links or IDs) | $0.0025 per video | $0.0015 if not found | 1 |
| Comments | `/v1/douyin/comments` | `videos`, optional `includeReplies` | $0.12 per 1,000 | $0.0008 | 10 |
| A creator's videos | `/v1/douyin/creator` | `creators` (profile links or `sec_uid`) | $0.25 per 1,000 | $0.0015 | 10 |

Prices as listed on 2027-01-02; the live ones are in [pricing.json](https://silklinedata.com/pricing.json).

Because you pay per record and not per call, the page size does not change the bill: 1,000 comments on one video are 100 pages of 10, and each page costs 10 × $0.00012 = $0.0012, above the $0.0008 minimum, so the 1,000 cost $0.12. A video with only 3 comments costs the minimum, $0.0008.

```bash
curl https://api.silklinedata.com/v1/douyin/comments \
  -H "Authorization: Bearer $SILKLINE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"videos": ["7652213670639231729"], "limit": 10}'
```

Each comment comes back as one record (`commentId`, `awemeId`, `parentCommentId`, `text`, `likeCount`, `replyCount`, `createdAt`, `isPinned` and the commenter's public profile), and `cursor` fetches the next page. A video link, a `v.douyin.com` share link or the numeric ID all work. A stored real answer, free to run, is on the [endpoint page](https://silklinedata.com/endpoints/douyin/comments).

### How to get Douyin comments through an API, replies included

It depends on whose video it is. For videos of an account that logs in to your app and authorises it, Douyin's own open platform returns the comments. For any other public video, send its link to `/v1/douyin/comments`: no Douyin account and no approval from the creator.

[`examples/douyin_comments.py`](examples/douyin_comments.py) does the whole thing, from a video link to a spreadsheet with each reply under its comment:

```bash
python3 examples/douyin_comments.py https://www.douyin.com/video/7652213670639231729 --limit 2000 --out comments.csv
```

- **Long threads:** it submits one job for up to 10,000 records, so there is no cursor loop to write. A single request returns up to 100.
- **Replies:** `includeReplies` adds them as ordinary records whose `parentCommentId` names the comment they answer. Comments with at least 2 replies are expanded, up to 20 replies each unless you change `maxRepliesPerComment`.
- **Cost:** replies count as records. 2,000 records in full pages of 10 cost $0.24; short pages are charged the $0.0008 minimum. The script prints what the job was charged.

### Connect Claude or ChatGPT to Douyin data

You need no Douyin account and no key to copy. In claude.ai, Claude Desktop or ChatGPT, add a custom connector (ChatGPT calls it a custom MCP server) with this address:

```
https://api.silklinedata.com/mcp/connect
```

A Silkline Data page opens; sign in and allow the app. That creates one key for the connection, which you can revoke on the [API keys page](https://silklinedata.com/keys). Then ask in plain words, for example *"What are people complaining about under this Douyin video?"* with the link. The assistant calls `douyin/comments`: 100 comments cost $0.012 at the prices in the table above. Step by step: [Claude](clients/claude-desktop.md), [ChatGPT](clients/chatgpt.md).

It reads public videos, comments and profiles. For the private figures of your own account, such as completion rate or audience, export them from Douyin's creator centre and give the file to the assistant.

## Weibo hot search, post search and comments

Weibo's official API works through users who authorise your app: their timeline, the accounts they follow, posting for them. Topic search is an advanced interface you apply for separately; keyword search, historical data and a post's full comments sit in the commercial data API for businesses, partly paid ([details](https://silklinedata.com/platforms/weibo)). These endpoints take any public hot search board, post or comment thread, per record, over REST or the MCP tools above:

| Step | Endpoint | Send | Price | Minimum per page | Records per page |
|---|---|---|---|---|---|
| Hot search board | `/v1/weibo/hot` | nothing | $0.06 per 1,000 | $0.002 | 50 |
| Search posts by keyword | `/v1/weibo/search` | `keyword` | $0.25 per 1,000 | $0.0015 | 10 |
| Comments | `/v1/weibo/comments` | `posts` (links or IDs), optional `includeReplies` | $0.40 per 1,000 | $0.0025 | 10 |

Prices as listed on 2027-01-02; the live ones are in [pricing.json](https://silklinedata.com/pricing.json).

You pay per record, not per call: one page of the hot search board is 50 rows, 50 × $0.00006 = $0.003, so taking it every hour for a day (24 calls) costs $0.072. 1,000 comments on one post are 100 pages of 10 at 10 × $0.0004 = $0.004 each, $0.40 in all; a post with only 3 comments costs the $0.0025 minimum.

```bash
curl https://api.silklinedata.com/v1/weibo/search \
  -H "Authorization: Bearer $SILKLINE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "特斯拉", "limit": 10}'
```

Each post comes back as one record (`postId`, `mblogid`, `url`, `text`, `authorName`, `authorId`, `authorIpLocation`, `publishedAt`, `reposts`, `comments`, `likes`, and `videoPlays`, `videoUrl` when it has a video), and `cursor` fetches the next page. For a date range use `/v1/weibo/advancedSearch`. No key yet? `curl https://api.silklinedata.com/v1/demo/weibo/hot` returns 5 cached hot search rows, free.

## Bilibili videos, comments, danmaku and subtitles

Bilibili's official API acts for uploaders who authorise your app: their account, their own videos and those videos' figures. Joining takes a company with a business licence, and other uploaders' videos and comments are out of reach ([details](https://silklinedata.com/platforms/bilibili/official-api)). These endpoints take any public video, over REST or the MCP tools above:

| Step | Endpoint | Send | Price | Minimum per page | Records per page |
|---|---|---|---|---|---|
| Search videos | `/v1/bilibili/search` | `keyword`, optional `searchOrder` | $0.30 per 1,000 | $0.004 | 20 |
| One video in full | `/v1/bilibili/video` | `videos` (links, BV IDs or b23.tv links) | $0.0025 per video | $0.0015 if not found | 1 |
| Comments | `/v1/bilibili/comments` | `videos`, optional `includeReplies` | $0.50 per 1,000 | $0.003 | 10 |
| Danmaku (on-screen comments) | `/v1/bilibili/danmaku` | `videos` | $0.30 per 1,000 | $0.003 | 15 |
| Subtitles with timings | `/v1/bilibili/subtitles` | `videos`, optional `subtitleLanguage` | $0.004 per video | $0.0025 if not found | 1 |

Prices as listed on 2027-01-02; the live ones are in [pricing.json](https://silklinedata.com/pricing.json).

You pay per record, not per call: 1,000 comments on one video are 100 pages of 10 at 10 × $0.0005 = $0.005 each, $0.50 in all; a video with only 3 comments costs the $0.003 minimum. Danmaku stop at 1,200 per video, which is $0.36.

```bash
curl https://api.silklinedata.com/v1/bilibili/comments \
  -H "Authorization: Bearer $SILKLINE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"videos": ["BV1hD4y1X7Rm"], "limit": 10}'
```

Each comment comes back as one record (`commentId`, `parentCommentId`, `bvid`, `text`, `likes`, `replyCount`, `publishedAt` and the commenter's public profile), and `cursor` fetches the next page. A video record carries `views`, `likes`, `coins`, `favorites`, `shares`, `comments`, `danmaku`, `tags` and `durationSeconds`; a danmaku record has its `text` and `timeSeconds`, the second of the video it appears at. For every reply under one comment use `/v1/bilibili/replies`. No key yet? `curl https://api.silklinedata.com/v1/demo/bilibili/search` returns a stored search answer, free.

### Which Bilibili API to use for video and comment data

First ask whose videos they are. For your own channel, or uploaders who authorise your app, use Bilibili's official API. For any other public video you need a third-party API, and three questions tell them apart:

- **How deep do the comments go?** Some services return only the first few comments of a video. Test with a video that has thousands, and check that you can get past the first page. Here a page is 10 comments, a request returns up to 100, and `cursor` carries on from there. A job takes up to 10,000 from one video at the same price, with no cursor loop.
- **Are the replies complete?** `includeReplies` adds only the replies Bilibili shows under each comment, so a long thread comes back partial. For the whole thread, send the comment's link to `/v1/bilibili/replies`: $0.40 per 1,000 replies, 3 to a page, minimum $0.0008 a page.
- **Which fields can be empty?** Ask for the fill rate, not only the field list. The [comments endpoint's page](https://silklinedata.com/endpoints/bilibili/comments) counts it on real records: the comment's text, time and video were always there, while the commenter's level, gender and bio can be empty.

One job for up to 5,000 comments of one video, $2.50 if it has that many:

```bash
curl https://api.silklinedata.com/v1/bilibili/comments/jobs \
  -H "Authorization: Bearer $SILKLINE_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: bilibili-comments-1" \
  -d '{"videos": ["BV1hD4y1X7Rm"], "commentSort": "newest", "limit": 5000}'
```

The answer has the job's `id`; follow it at `/v1/jobs/{id}` and collect the records from `/v1/jobs/{id}/results` ([how jobs work](https://silklinedata.com/docs)).

## Zhihu answers and WeChat articles

Start with the official APIs, because they differ. Zhihu opened a data platform in 2026 that gives questions and answers over REST or MCP, with 1,000 free calls a day; for a small Zhihu-only job, try it first ([details](https://silklinedata.com/platforms/zhihu/official-api)). WeChat's official API runs your own Official Account and has no interface for another account's articles or read counts ([details](https://silklinedata.com/platforms/wechat/official-api)). These endpoints read public content on both with the same key, over REST or the MCP tools above:

| Step | Endpoint | Send | Price | Minimum per page | Records per page |
|---|---|---|---|---|---|
| Search Zhihu | `/v1/zhihu/search` | `keyword`, optional `searchType`, `sort`, `timeRange` | $0.15 per 1,000 | $0.0015 | 16 |
| Every answer to a question | `/v1/zhihu/question` | `questions` (links or IDs) | $0.04 per 1,000 | $0.0015 | 59 |
| Comments on an answer or pin | `/v1/zhihu/comments` | `answers`, optional `includeReplies` | $0.25 per 1,000 | $0.0015 | 10 |
| Search WeChat articles | `/v1/wechat/search` | `keyword`, optional `sort`, `publishTime` | $1.20 per 1,000 | $0.015 | 20 |
| An account's articles | `/v1/wechat/account` | `accounts` (IDs or any article link) | $2.50 per 1,000 | $0.04 | 28 |
| Article full text | `/v1/wechat/article` | `articles` (links) | $0.015 per article | $0.01 | 1 |
| Reads, likes, shares, saves | `/v1/wechat/stats` | `articles` (links) | $0.015 per article | $0.008 | 1 |

Prices as listed on 2027-01-02; the live ones are in [pricing.json](https://silklinedata.com/pricing.json).

Two worked examples at full pages: 590 answers to one Zhihu question are 10 pages of 59 × $0.00004 = $0.00236, $0.0236 in all. Finding 100 WeChat articles on a keyword is 5 pages of 20 × $0.0012 = $0.024, $0.12; reading 20 of them in full adds $0.30, and their read and like counts another $0.30.

```bash
curl https://api.silklinedata.com/v1/zhihu/question \
  -H "Authorization: Bearer $SILKLINE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"questions": ["https://www.zhihu.com/question/614920801"], "limit": 10}'
```

Each answer comes back as one record (`answerId`, `questionTitle`, `text`, `voteupCount`, `commentCount`, `createdAt` and the author's public profile). A WeChat article has its `title`, `accountName`, `publishedAt`, `text` and `imageUrls`; the counts come from `/v1/wechat/stats`.

## Taobao and JD products and reviews

Taobao's official product search is the affiliate one, for people promoting Taobao items; its seller interfaces cover only the seller's own shop, and its rating API only the authorising seller's own ratings, back 180 days ([details](https://silklinedata.com/platforms/taobao)). JD's merchant platform covers a seller's own products and orders, its keyword query needs a separate application and may only be used to promote JD products, and we found no official interface that reads the full buyer review list of any product ([details](https://silklinedata.com/platforms/jd)). These endpoints take any public listing, per record, with no seller authorisation:

| Step | Endpoint | Send | Price | Minimum per page | Records per page |
|---|---|---|---|---|---|
| Search Taobao | `/v1/taobao/search` | `keywords`, optional `sort`, `tmallOnly`, `minPrice`, `maxPrice` | $5 per 1,000 | $0.03 | 10 |
| Taobao product details | `/v1/taobao/product` | `items` (IDs or links) | $0.05 per product | $0.03 | 1 |
| Taobao buyer reviews | `/v1/taobao/reviews` | `items` | $6 per 1,000 | $0.04 | 10 |
| Search JD | `/v1/jd/search` | `keywords`, optional `sort`, `brand`, `minPrice`, `maxPrice` | $5 per 1,000 | $0.03 | 10 |
| JD buyer reviews | `/v1/jd/reviews/jobs` (job) | `items`, optional `maxResultsPerItem`, `sinceDate` | $10 per 1,000 | $0.04 | 7 |

Prices as listed on 2027-01-02; the live ones are in [pricing.json](https://silklinedata.com/pricing.json). The trial credit covers all five.

You pay per record, and each page of each item costs at least the minimum: 100 Taobao results for one keyword are 10 pages of 10 × $0.005 = $0.05, $0.50 in all; 100 reviews of one Taobao item are 10 pages of 10 × $0.006 = $0.06, $0.60 in all, while an item with 3 reviews costs the $0.04 minimum. 70 JD reviews are 10 pages of 7 × $0.01 = $0.07, $0.70 in all.

```bash
curl https://api.silklinedata.com/v1/taobao/reviews \
  -H "Authorization: Bearer $SILKLINE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items": ["672400567264"], "limit": 10}'
```

Each review comes back as one record (`reviewId`, `productId`, `text`, `rating`, `reviewedAt`, `sku`, `imageUrls`, `likeCount`, `followUpText`, `reviewerNickname` and more), and `cursor` fetches the next page. JD reviews run only as a job: `POST /v1/jd/reviews/jobs` with `{"items": ["100008348542"], "limit": 7}`, then read `GET /v1/jobs/{id}/results` when it has finished; each record carries `score`, `skuColor`, `skuSize`, `followUpText`, `shopReply` and the product's `goodRate`.

## A pay-as-you-go API for China social media and e-commerce data

One key and one prepaid balance cover both sides: what people say on Xiaohongshu, Douyin, Weibo and Bilibili, and what is sold on Taobao, JD, 1688 and Xianyu. No subscription, no minimum plan, no sales call. You pay per record, top up from $10, and the balance you buy does not expire while your account is open.

What one brand check costs, with full pages:

| You want | Endpoint | Per 1,000 | Minimum per page | This much | Costs |
|---|---|---|---|---|---|
| Xiaohongshu notes that mention the brand | `/v1/xiaohongshu/search` | $0.80 | $0.010 | 100 notes | $0.08 |
| Comments under one Douyin video | `/v1/douyin/comments` | $0.12 | $0.0008 | 1,000 comments | $0.12 |
| Its listings on Taobao | `/v1/taobao/search` | $5 | $0.03 | 100 products | $0.50 |
| Buyer reviews of one Taobao item | `/v1/taobao/reviews` | $6 | $0.04 | 100 reviews | $0.60 |
| Factory offers on 1688 | `/v1/1688/search` | $1 | $0.020 | 90 offers | $0.09 |
| Second-hand listings on Xianyu | `/v1/xianyu/search` | $10 | $0.06 | 20 listings | $0.20 |

That is $1.59 for 1,410 records. Prices as listed on 2027-01-02; the live ones are in [pricing.json](https://silklinedata.com/pricing.json).

Two things to compare before you choose any pay-as-you-go provider. First, per call or per record: a price per call looks lower until you count how many records one call returns. Second, what an empty answer costs: here a search that finds nothing pays the endpoint's nothing-found price, and errors and timeouts are free. If you only need your own shop's orders or your own account's posts, the platforms' official APIs are the better place to start.

## Pricing

You pay for the records delivered or the endpoint minimum for each page, whichever is more; an item that is looked up and has nothing there pays the endpoint's nothing-found price, and timeouts and errors, on our side or the platform's, are not charged.

Some of the prices, as listed on 2027-01-02 (the live numbers for every endpoint are in [pricing.json](https://silklinedata.com/pricing.json)):

| Endpoint | Per 1,000 records | Minimum per page | Records per page |
|---|---|---|---|
| Weibo hot search (`/v1/weibo/hot`) | $0.06 | $0.002 | 50 |
| Weibo post comments (`/v1/weibo/comments`) | $0.40 | $0.0025 | 10 |
| Douyin video comments (`/v1/douyin/comments`) | $0.12 | $0.0008 | 10 |
| Bilibili video comments (`/v1/bilibili/comments`) | $0.50 | $0.003 | 10 |
| Xiaohongshu note comments (`/v1/xiaohongshu/comments`) | $1.20 | $0.008 | 10 |
| Xiaohongshu note search (`/v1/xiaohongshu/search`) | $0.80 | $0.010 | 20 |
| Douyin video search (`/v1/douyin/search`) | $5.00 | $0.03 | 10 |
| Taobao product search (`/v1/taobao/search`) | $5.00 | $0.03 | 10 |

Each endpoint's price per record and minimum per page are in [ENDPOINTS.md](ENDPOINTS.md) and on the [pricing page](https://silklinedata.com/pricing). Asking for more records than you need costs more, so set `limit` to what you need. Sending the same call again is charged again: if a call timed out, check `list_requests` or the [Requests page](https://silklinedata.com/requests) first.

Add funds on the [billing page](https://silklinedata.com/billing) by card, Link, Apple Pay, Google Pay, WeChat Pay, Alipay or USDT. Each top-up adds a payment fee of 5% plus $0.50, the same whichever way you pay, shown before you pay.

## Errors

Without a key, with a wrong key or with too little balance, the tool answers with what happened, whether anything was charged and where to fix it. Short-lived failures (a rate limit, a timeout, a busy moment) say you can try again.

## Keep your key safe

Put the key in your client's secret settings or an environment variable, not in a prompt, a committed file or a URL you share. Every example in this repository uses a placeholder (`slk_YOUR_KEY` or `$SILKLINE_API_KEY`); none contains a real key.

## Examples

One `curl` you can run before you have a key (Weibo hot search, five cached records, nothing charged), and three scripts in [`examples/`](examples/) that call the REST API with your key (Python standard library only):

- `export_csv.py`: one endpoint to a CSV, paging until a record count or a spending cap.
- `compare_platforms.py`: one keyword on Xiaohongshu, Douyin and Weibo, a table and a CSV.
- `douyin_comments.py`: the comments and replies under one Douyin video, threaded, in a CSV.

## What is in this repository

The plugin ([`plugin/`](plugin/): manifests for Claude Code, Codex and Cursor, the MCP connection, the skills), the marketplace files that point each client at it, connection settings for other clients, the examples, the list of endpoints, and the [`server.json`](server.json) this server is registered with in the official MCP Registry as `com.silklinedata/silkline`. The server itself is hosted at `https://api.silklinedata.com/mcp`; there is nothing to run locally.

Silkline Data (silklinedata.com, Silkline Data LLC) is not related to silkline.ai, the procurement software company.

[中文说明](README.zh-CN.md)

## Links

[silklinedata.com](https://silklinedata.com) · [GitHub](https://github.com/silklinedata) · [X](https://x.com/silklinedata)

Without an agent: the same API from code with [silkline for Python](https://github.com/silklinedata/silkline-python) and [silkline for Node.js](https://github.com/silklinedata/silkline-node). Free data: China's five hot lists in English, one CSV a day, in [china-trending-daily](https://github.com/silklinedata/china-trending-daily).

If this saves you a scraper, a star helps other people find it.
