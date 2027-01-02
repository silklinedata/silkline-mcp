# Silkline Data MCP：小红书、抖音、微博、淘宝、京东的数据，让 AI 自己去取

**数据不再是你的 AI 的上限。**

在 Claude Code、Cursor、Codex 里说一句「找 20 篇这个月讲露营的小红书笔记，总结大家在抱怨什么」，AI 就自己去取回来：笔记、视频、评论、热搜、商品、评价，都是当下的公开数据，整理好的 JSON。35 个平台、300 多个接口，一个地址、一个 key，按条付费，不用订阅，不用装任何东西。

![十个平台的十条记录从一面网页文字里被取出来，落成 JSON，每条上面标着它的接口](assets/silkline-mcp.gif)

```bash
claude plugin marketplace add silklinedata/silkline-mcp
claude plugin install silkline@silkline
```

Claude Code 会问一次 key，装完就能用。新账号送 0.10 美元试用额度，30 天有效，不用绑卡（有的账号要先连一次 GitHub，或在首次充值时给）。[拿 key](https://silklinedata.com/keys) · [全部接口和价格](ENDPOINTS.md) · [价格页](https://silklinedata.com/zh/pricing) · [English](README.md)

## 能取什么

| 平台 | 常用的接口 |
|---|---|
| 小红书 | 按关键词搜笔记、笔记详情、笔记评论、博主主页和他的笔记、话题下的笔记、商品和商品评价；蒲公英的博主报价和数据报告 |
| 抖音 | 热榜、按关键词搜视频、视频详情和评论、达人主页和作品；抖音电商的商品和评价；星图的达人数据 |
| 微博 | 热搜榜、按关键词搜微博、博主的微博、评论和转发 |
| 淘宝、京东、1688、闲鱼 | 按关键词搜商品（四家都有）；淘宝和京东的商品详情、店铺商品；淘宝、京东、1688 的买家评价（京东评价可以按规格、按起始日期取） |
| B 站、知乎、公众号、快手、豆瓣 | 搜索、热榜、视频或文章详情、评论、B 站弹幕和字幕；另有头条的文章和视频详情 |
| TikTok、Instagram、YouTube、X、Reddit、Threads、Telegram | 搜索、帖子和视频、评论、主页；另有亚马逊和速卖通的商品搜索 |

每个接口返回哪些字段、每条多少钱，都在 [ENDPOINTS.md](ENDPOINTS.md)；AI 自己用 `search_endpoints` 查到的那份是最新的。

## 为什么用它

- **不用自己写爬虫。** 每个平台一套登录、一套页面、隔几周坏一次，这些都不归你管了。
- **AI 知道有什么数据。** 它先搜接口目录（免费、不用 key），看到参数和每条的价，再去调。
- **花多少看得见。** 每次返回都写着这次收了多少、余额还剩多少；可以给一批任务定花费上限。
- **不占上下文。** 一共七个工具，不是 300 多个。
- **没取到不收冤枉钱。** 按返回的条数收，我们这边出错或超时不收。

## 安装

### 装插件（MCP 服务器加四个技能）

| 客户端 | 命令 |
|---|---|
| Claude Code | `claude plugin marketplace add silklinedata/silkline-mcp`，再 `claude plugin install silkline@silkline`，它会问一次 key |
| Codex | `codex plugin marketplace add silklinedata/silkline-mcp`，再 `codex plugin add silkline@silkline`；在 Codex 运行的环境里 `export SILKLINE_API_KEY=slk_...` |
| Cursor | 插件清单在 [`.cursor-plugin/`](.cursor-plugin/)。上 Cursor 插件市场之前，先按普通 MCP 服务器接：[clients/cursor.md](clients/cursor.md) |

### 点一下就装

[![Add to Cursor](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/install-mcp?name=silkline&config=eyJ1cmwiOiJodHRwczovL2FwaS5zaWxrbGluZWRhdGEuY29tL21jcCIsImhlYWRlcnMiOnsiQXV0aG9yaXphdGlvbiI6IkJlYXJlciAke2VudjpTSUxLTElORV9BUElfS0VZfSJ9fQ%3D%3D) [![Add to VS Code](https://img.shields.io/badge/VS_Code-Add_MCP_server-0A0A0B?style=for-the-badge)](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522silkline%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fapi.silklinedata.com%252Fmcp%2522%252C%2522headers%2522%253A%257B%2522Authorization%2522%253A%2522Bearer%2520slk_YOUR_KEY%2522%257D%257D)

Cursor 的按钮从环境变量 `SILKLINE_API_KEY` 读 key。VS Code 的按钮会打开这个服务器的设置，请求头里是 `slk_YOUR_KEY`，保存之前换成你的 key。

### 只接 MCP 服务器

1. 在 [silklinedata.com](https://silklinedata.com) 登录，到 [API keys 页](https://silklinedata.com/keys)建一个 key。
2. 把服务器加进你的客户端：地址 `https://api.silklinedata.com/mcp`（Streamable HTTP），请求头 `Authorization: Bearer slk_...`。
3. 直接用中文说要什么。

| 客户端 | 怎么接 |
|---|---|
| Claude Code | `claude mcp add --transport http silkline https://api.silklinedata.com/mcp --header "Authorization: Bearer $SILKLINE_API_KEY"`，细节见 [clients/claude-code.md](clients/claude-code.md) |
| Claude Desktop 和 claude.ai | 加自定义连接器 `https://api.silklinedata.com/mcp/connect`，它让你登录、点同意，key 自动建好：[clients/claude-desktop.md](clients/claude-desktop.md) |
| ChatGPT | 加自定义 MCP 服务器 `https://api.silklinedata.com/mcp/connect`，认证选 OAuth，它让你登录、点同意，key 自动建好：[clients/chatgpt.md](clients/chatgpt.md) |
| Cursor | `~/.cursor/mcp.json`：[clients/cursor.md](clients/cursor.md) |
| VS Code（GitHub Copilot） | `.mcp.json` 或 `~/.copilot/mcp-config.json`：[clients/vscode.md](clients/vscode.md) |
| Codex | `~/.codex/config.toml`：[clients/codex.md](clients/codex.md) |
| Gemini CLI | 一条命令：[clients/gemini-cli.md](clients/gemini-cli.md) |
| 其他支持 Streamable HTTP 的客户端 | [clients/other.md](clients/other.md) |

想让 AI 自己装：让它读 [llms-install.md](llms-install.md)。

只能填地址、填不了请求头的客户端，用 `https://api.silklinedata.com/mcp/connect`，它让你登录。不要把 key 写进地址：地址会留在历史记录、日志和截图里。key 泄露了就到 API keys 页作废它，再建一个。

## 工具

| 工具 | 做什么 | 要 key | 收钱 |
|---|---|---|---|
| `search_endpoints` | 按关键词（中英都行）和平台找接口：接口名、一条记录有哪些字段（`returns`）、每条价、参数 | 不要 | 不收 |
| `call_endpoint` | 调一个接口取数，`limit` 1 到 100，`cursor` 接着翻 | 要 | 按返回的条数 |
| `start_job`、`get_job` | 一次要 100 条以上：开一个后台任务，`limit` 同时是花费上限；用 `get_job` 看进度、取结果 | 要 | 按交付的条数 |
| `list_requests` | 你的每次调用：接口、参数、条数、花了多少、为什么失败；给 `request_id` 只看一条 | 要 | 不收 |
| `get_usage` | 每天每个接口花了多少 | 要 | 不收 |
| `get_balance` | 余额（已付、试用、跑着的调用占着的）和充值页 | 要 | 不收 |

## 技能

| 技能 | 用来 |
|---|---|
| `silkline-find-endpoint` | 需求说不清时先问清楚，报一到三个接口和价，先小量试一次再放大 |
| `silkline-export-table` | 几百几千条导成 CSV 或 JSON：先说好花费上限，翻页或开任务，去重，检查文件 |
| `silkline-cross-platform` | 同一个关键词在小红书、抖音、微博上各怎么说，放一张表里比 |
| `silkline-spend` | 某次调用花了多少、为什么是空的、今天花了多少、余额还有多少 |

## 一次对话是什么样

下面是 2026-12-09 的真实返回，删短了。AI 先搜接口（免费）：

```jsonc
// search_endpoints { "query": "xiaohongshu notes search", "limit": 1 }
{
  "endpoints": [
    {
      "endpoint": "xiaohongshu/search",
      "title": "Search notes by keyword",
      "price_usd": { "result": "0.001200" },   // 每条 0.0012 美元
      "min_per_page_usd": "0.015000",          // 一页最多按这个数收
      "params": [{ "name": "keyword", "type": "string", "required": true }],
      "returns": ["noteId", "url", "title", "description", "publishedAt", "likes", "collects", "comments", "shares"]
      // … 还有 16 个字段
    }
  ]
}
```

再调它挑中的接口，返回里写着这次收了多少：

```jsonc
// call_endpoint { "endpoint": "xiaohongshu/search", "params": { "keyword": "圣诞礼物" }, "limit": 10 }
{
  "meta": { "charged_usd": "0.015000", "balance_usd": "10.752240", "items": 10 },
  "cursor": "…",
  "data": [
    {
      "type": "note",
      "noteId": "6ae8b53600000000340340c0",
      "title": "圣诞节有没有小众一点的礼物",
      "publishedAt": "2026-11-02T16:07:18Z",
      "likes": 1013,
      "collects": 449,
      "comments": 1502,
      "shares": 91
      // … 正文、作者、封面、图片
    }
    // … 还有 9 条
  ]
}
```

要 100 条以上，或者接口本身只能按任务跑（比如京东评价），就开一个后台任务，`limit` 同时是花费上限：

```jsonc
// start_job { "endpoint": "jd/reviews", "params": { "items": ["100008348542"] }, "limit": 10 }
{ "id": "job_01M9CVK3FTZ1X537MZRFF14JGD", "status": "queued", "reserved_usd": "0.140000" }

// get_job { "job_id": "job_01M9CVK3FTZ1X537MZRFF14JGD" }，十秒后
{ "status": "succeeded", "items": 10, "charged_usd": "0.100000" }

// get_job { "job_id": "job_01M9CVK3FTZ1X537MZRFF14JGD", "action": "results" }
{
  "data": [
    { "type": "review", "score": 5, "reviewedAt": "2023-10-12T00:08:15Z", "skuColor": "黑色", "skuSize": "128GB",
      "text": "屏幕音效：看着舒适不疲劳，买之前还担心通话声音会不会很小，实际使用声音挺大的…", "goodRate": 96 }
    // … 还有 9 条
  ]
}
```

## 示例脚本

还没有 key 也能先跑一条：`curl https://api.silklinedata.com/v1/demo/weibo/hot`，回微博热搜缓存的 5 条，不收钱。[`examples/`](examples/) 里三个只用 Python 标准库的脚本：`export_csv.py` 把一个接口翻页导成 CSV，到条数或花费上限就停；`compare_platforms.py` 同一个关键词在小红书、抖音、微博各搜一次，出一张表和一个 CSV；`douyin_comments.py` 把一条抖音视频下的评论和回复取成一张表。前两个在 2026-12-07 用真实数据跑过，结果写在 [examples/README.md](examples/README.md)。

## 有没有能查小红书、抖音的 MCP 服务？

有，这个就是：一个托管好的地址同时管小红书和抖音，Claude、Cursor、Codex 这类 AI 助手接上以后，聊天时就能实时搜小红书笔记和抖音视频。只要一个 Silkline Data 的 key，不用小红书或抖音账号，不用扫码，也不用装东西。它只读公开数据，不发帖、不点赞、不评论；要往自己账号上发内容，请用专门做发布的工具。

地址后面加 `platforms`，除了七个通用工具，这两个平台的每个接口也各成一个工具：

```bash
claude mcp add --transport http silkline \
  "https://api.silklinedata.com/mcp?platforms=xiaohongshu,douyin" \
  --header "Authorization: Bearer $SILKLINE_API_KEY"
```

| 对 AI 说 | 用到的接口 | 花多少 |
|---|---|---|
| 「搜 20 篇讲露营的小红书笔记」 | `xiaohongshu/search`，1 页 20 条 | 0.016 美元 |
| 「挑最好的 5 篇读全文」 | `xiaohongshu/note`，5 篇 | 0.06 美元 |
| 「评论里大家在抱怨什么」（100 条评论） | `xiaohongshu/comments`，10 页，每页 10 条 | 0.12 美元 |
| 「同一个话题再找 10 条抖音视频」 | `douyin/search`，1 页 10 条 | 0.05 美元 |
| 「看最火那条的 100 条评论」 | `douyin/comments`，10 页，每页 10 条 | 0.012 美元 |

整段对话一共 0.258 美元。按 2027-01-02 站上的价、每页都取满算的；一页没取满，按每页最低收。实时价在 [pricing.json](https://silklinedata.com/pricing.json)。

还没有 key 也能先看有哪些接口，`search_endpoints` 免费，不用 key：

```bash
curl -X POST https://api.silklinedata.com/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"search_endpoints","arguments":{"query":"小红书 搜索笔记","limit":3}}}'
```

各个客户端怎么接，见[小红书 MCP 页](https://silklinedata.com/zh/xiaohongshu-mcp)。

## 小红书笔记和评论

小红书的官方 API 给商家用（店铺的商品、库存、订单、售后），不给笔记和评论。从搜笔记到整串评论，下面四个接口都能取，走 REST 或上面的 MCP 工具都行：

| 步骤 | 接口 | 传什么 | 每 1,000 条 | 每页最低 | 每页条数 |
|---|---|---|---|---|---|
| 找笔记 | `/v1/xiaohongshu/search` | `keyword` | 0.80 美元 | 0.010 美元 | 20 |
| 读整篇笔记 | `/v1/xiaohongshu/note` | `notes`（链接或编号） | 每篇 0.012 美元 | 0.012 美元 | 1 |
| 评论 | `/v1/xiaohongshu/comments` | `notes`，可选 `includeReplies` | 1.20 美元 | 0.008 美元 | 10 |
| 评论连同全部回复 | `/v1/xiaohongshu/replies` | `notes` | 1.50 美元 | 0.008 美元 | 9（只一页） |

价格是 2027-01-02 站上列的，实时的看 [pricing.json](https://silklinedata.com/pricing.json)。笔记链接、24 位笔记编号、`xhslink.com` 分享链接都能用。

```bash
curl https://api.silklinedata.com/v1/xiaohongshu/comments \
  -H "Authorization: Bearer $SILKLINE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"notes": ["6a9effd100000000260140a4"], "limit": 10}'
```

每条评论回一条记录（`commentId`、`parentCommentId`、`noteId`、`text`、`likes`、`replyCount`、`publishedAt` 和评论人的公开资料），用 `cursor` 取下一页。一份存下的真实返回在[接口页](https://silklinedata.com/endpoints/xiaohongshu/comments)，免费跑。

## 抖音视频、评论和达人

抖音的官方 API 只能读登录你的应用并授权的用户的数据；关键词搜索是特殊权限，只能申请和自身业务相关的词，只返回最近 1 天的视频（[详见](https://silklinedata.com/zh/platforms/douyin)）。下面这几个接口能取任何公开的视频、评论和达人，按条收，走 REST 或上面的 MCP 工具都行：

| 步骤 | 接口 | 传什么 | 价 | 每页最低 | 每页条数 |
|---|---|---|---|---|---|
| 找视频 | `/v1/douyin/search` | `keyword` | 每 1,000 条 5.00 美元 | 0.03 美元 | 10 |
| 读一条视频的全部信息 | `/v1/douyin/video` | `videos`（链接或编号） | 每条 0.0025 美元 | 查不到收 0.0015 美元 | 1 |
| 评论 | `/v1/douyin/comments` | `videos`，可选 `includeReplies` | 每 1,000 条 0.12 美元 | 0.0008 美元 | 10 |
| 达人的视频 | `/v1/douyin/creator` | `creators`（主页链接或 `sec_uid`） | 每 1,000 条 0.25 美元 | 0.0015 美元 | 10 |

价格是 2027-01-02 站上列的，实时的看 [pricing.json](https://silklinedata.com/pricing.json)。

按条收、不按调用次数收，所以每页几条不影响花多少：一条视频的 1,000 条评论是 100 页、每页 10 条，每页 10 × 0.00012 = 0.0012 美元，高于每页最低 0.0008 美元，1,000 条一共 0.12 美元；只有 3 条评论的视频收每页最低 0.0008 美元。

```bash
curl https://api.silklinedata.com/v1/douyin/comments \
  -H "Authorization: Bearer $SILKLINE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"videos": ["7652213670639231729"], "limit": 10}'
```

每条评论回一条记录（`commentId`、`awemeId`、`parentCommentId`、`text`、`likeCount`、`replyCount`、`createdAt`、`isPinned` 和评论人的公开资料），用 `cursor` 取下一页。视频链接、`v.douyin.com` 分享链接、数字编号都能用。一份存下的真实返回在[接口页](https://silklinedata.com/endpoints/douyin/comments)，免费跑。

### 怎么用 API 取抖音评论，连回复一起？

先看是谁的视频。账号本人登录你的应用并授权的，抖音开放平台能返回他自己视频下的评论；别人的公开视频，把链接发给 `/v1/douyin/comments` 就行，不用抖音账号，也不用作者同意授权。

[`examples/douyin_comments.py`](examples/douyin_comments.py) 从一条视频链接直接做到一张表，回复排在它回的那条评论下面：

```bash
python3 examples/douyin_comments.py https://www.douyin.com/video/7652213670639231729 --limit 2000 --out comments.csv
```

- **评论多的视频**：脚本交一个任务，最多取 10,000 条，不用自己写翻页；单次请求最多回 100 条。
- **回复**：带上 `includeReplies`，回复也是一条条记录，`parentCommentId` 写着它回的是哪条。至少有 2 条回复的评论才展开，每条默认最多取 20 条回复，用 `maxRepliesPerComment` 改。
- **花多少**：回复也按条算。2,000 条、每页满 10 条，一共 0.24 美元；不满的页按每页最低 0.0008 美元收。跑完会打印这次收了多少。

### Claude 或 ChatGPT 怎么接入抖音数据？

不用抖音账号，也不用复制 key。在 claude.ai、Claude Desktop 或 ChatGPT 里加一个自定义连接器（ChatGPT 里叫自定义 MCP 服务器），地址填：

```
https://api.silklinedata.com/mcp/connect
```

会打开 Silkline Data 的页面，登录、点允许就接上了。这一步会给这个连接单独建一把 key，在 [API keys 页](https://silklinedata.com/keys)看得到，随时能作废。之后直接问，比如贴一条抖音链接，说「这条视频下面大家在抱怨什么」。AI 会去调 `douyin/comments`，按上面表里的价，100 条评论 0.012 美元。分步说明：[Claude](clients/claude-desktop.md)、[ChatGPT](clients/chatgpt.md)（英文）。

它读的是公开的视频、评论和主页。自己账号后台才有的数，比如完播率、粉丝画像，要从抖音创作者中心导出，再把文件交给 AI。

## 微博热搜、搜索和评论

微博的官方 API 通过授权你应用的用户来用：他的时间线、他关注的账号、代他发微博。话题搜索是要单独申请的高级接口；关键词搜索、历史数据和一条微博的全部评论在面向企业的商业数据 API 里，部分收费（[详见](https://silklinedata.com/zh/platforms/weibo)）。下面这几个接口能取任何公开的热搜、微博和评论，按条收，走 REST 或上面的 MCP 工具都行：

| 步骤 | 接口 | 传什么 | 价 | 每页最低 | 每页条数 |
|---|---|---|---|---|---|
| 看热搜榜 | `/v1/weibo/hot` | 不用传 | 每 1,000 条 0.06 美元 | 0.002 美元 | 50 |
| 按关键词搜微博 | `/v1/weibo/search` | `keyword` | 每 1,000 条 0.25 美元 | 0.0015 美元 | 10 |
| 评论 | `/v1/weibo/comments` | `posts`（链接或编号），可选 `includeReplies` | 每 1,000 条 0.40 美元 | 0.0025 美元 | 10 |

价格是 2027-01-02 站上列的，实时的看 [pricing.json](https://silklinedata.com/pricing.json)。

按条收、不按调用次数收：热搜榜一页 50 条，50 × 0.00006 = 0.003 美元，每小时取一次，一天 24 次是 0.072 美元；一条微博的 1,000 条评论是 100 页、每页 10 × 0.0004 = 0.004 美元，一共 0.40 美元；只有 3 条评论的微博收每页最低 0.0025 美元。

```bash
curl https://api.silklinedata.com/v1/weibo/search \
  -H "Authorization: Bearer $SILKLINE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "特斯拉", "limit": 10}'
```

每条微博回一条记录（`postId`、`mblogid`、`url`、`text`、`authorName`、`authorId`、`authorIpLocation`、`publishedAt`、`reposts`、`comments`、`likes`，带视频的还有 `videoPlays`、`videoUrl`），用 `cursor` 取下一页。要加日期范围用 `/v1/weibo/advancedSearch`。还没有 key 可以先跑 `curl https://api.silklinedata.com/v1/demo/weibo/hot`，回热搜缓存的 5 条，不收钱。

## B 站视频、评论、弹幕和字幕

B 站的官方 API 替授权你应用的 UP 主办事：他的账号、他自己的视频和这些视频的数据。接入要有营业执照的公司，别的 UP 主的视频和评论取不到（[详见](https://silklinedata.com/zh/platforms/bilibili/official-api)）。下面这几个接口能取任何公开的视频，走 REST 或上面的 MCP 工具都行：

| 步骤 | 接口 | 传什么 | 价 | 每页最低 | 每页条数 |
|---|---|---|---|---|---|
| 搜视频 | `/v1/bilibili/search` | `keyword`，可选 `searchOrder` | 每 1,000 条 0.30 美元 | 0.004 美元 | 20 |
| 读一条视频的全部信息 | `/v1/bilibili/video` | `videos`（链接、BV 号或 b23.tv 短链） | 每条 0.0025 美元 | 查不到收 0.0015 美元 | 1 |
| 评论 | `/v1/bilibili/comments` | `videos`，可选 `includeReplies` | 每 1,000 条 0.50 美元 | 0.003 美元 | 10 |
| 弹幕 | `/v1/bilibili/danmaku` | `videos` | 每 1,000 条 0.30 美元 | 0.003 美元 | 15 |
| 带时间的字幕 | `/v1/bilibili/subtitles` | `videos`，可选 `subtitleLanguage` | 每条视频 0.004 美元 | 查不到收 0.0025 美元 | 1 |

价格是 2027-01-02 站上列的，实时的看 [pricing.json](https://silklinedata.com/pricing.json)。

按条收、不按调用次数收：一条视频的 1,000 条评论是 100 页、每页 10 × 0.0005 = 0.005 美元，一共 0.50 美元；只有 3 条评论的视频收每页最低 0.003 美元。弹幕每条视频最多取 1,200 条，是 0.36 美元。

```bash
curl https://api.silklinedata.com/v1/bilibili/comments \
  -H "Authorization: Bearer $SILKLINE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"videos": ["BV1hD4y1X7Rm"], "limit": 10}'
```

每条评论回一条记录（`commentId`、`parentCommentId`、`bvid`、`text`、`likes`、`replyCount`、`publishedAt` 和评论人的公开资料），用 `cursor` 取下一页。视频记录里有播放 `views`、点赞 `likes`、投币 `coins`、收藏 `favorites`、分享 `shares`、评论数 `comments`、弹幕数 `danmaku`、标签 `tags` 和时长 `durationSeconds`；弹幕记录里有 `text` 和它出现在第几秒 `timeSeconds`。要一条评论下的全部回复用 `/v1/bilibili/replies`。还没有 key 可以先跑 `curl https://api.silklinedata.com/v1/demo/bilibili/search`，回一份存好的搜索结果，不收钱。

### 取 B 站视频和评论，该用哪种接口？

先看是谁的视频。自己的号，或者 UP 主授权了你的应用，用 B 站官方 API；别人的公开视频只能用第三方接口，挑的时候问三件事：

- **评论能翻多深？** 有的服务一条视频只回最前面几条。拿一条有几千条评论的视频去试，看第一页之后还取不取得到。这里一页 10 条，单次请求最多 100 条，用 `cursor` 接着取；交一个任务，一条视频最多取 10,000 条，价一样，不用自己写翻页。
- **回复全不全？** `includeReplies` 只带上 B 站在每条评论下面直接显示的那几条，回复多的会不全。要整串回复，把评论链接发给 `/v1/bilibili/replies`：每 1,000 条 0.40 美元，每页 3 条，每页最低 0.0008 美元。
- **哪些字段会空？** 别只看字段表，要问填充率。[评论接口的页面](https://silklinedata.com/zh/endpoints/bilibili/comments)按真实记录数过：评论的文字、时间和所属视频每条都有，评论人的等级、性别、签名可能是空的。

交一个任务，取一条视频的最多 5,000 条评论，真有这么多就是 2.50 美元：

```bash
curl https://api.silklinedata.com/v1/bilibili/comments/jobs \
  -H "Authorization: Bearer $SILKLINE_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: bilibili-comments-1" \
  -d '{"videos": ["BV1hD4y1X7Rm"], "commentSort": "newest", "limit": 5000}'
```

回来的内容里有任务的 `id`：进度看 `/v1/jobs/{id}`，结果从 `/v1/jobs/{id}/results` 取（[任务怎么用](https://silklinedata.com/zh/docs)）。

## 知乎回答和微信公众号文章

两家的官方 API 差别很大，先看官方的。知乎 2026 年开了数据开放平台，走 REST 或 MCP 读问题和回答，每天 1,000 次免费；只要知乎、量又小，先用它（[详见](https://silklinedata.com/zh/platforms/zhihu/official-api)）。微信的官方 API 管的是你自己的公众号，没有读别家文章或阅读数的接口（[详见](https://silklinedata.com/zh/platforms/wechat/official-api)）。下面这几个接口用同一个 key 读两边的公开内容，走 REST 或上面的 MCP 工具都行：

| 步骤 | 接口 | 传什么 | 价 | 每页最低 | 每页条数 |
|---|---|---|---|---|---|
| 搜知乎 | `/v1/zhihu/search` | `keyword`，可选 `searchType`、`sort`、`timeRange` | 每 1,000 条 0.15 美元 | 0.0015 美元 | 16 |
| 一个问题下的全部回答 | `/v1/zhihu/question` | `questions`（链接或编号） | 每 1,000 条 0.04 美元 | 0.0015 美元 | 59 |
| 回答或想法的评论 | `/v1/zhihu/comments` | `answers`，可选 `includeReplies` | 每 1,000 条 0.25 美元 | 0.0015 美元 | 10 |
| 搜公众号文章 | `/v1/wechat/search` | `keyword`，可选 `sort`、`publishTime` | 每 1,000 条 1.20 美元 | 0.015 美元 | 20 |
| 一个公众号发过的文章 | `/v1/wechat/account` | `accounts`（编号或任意一篇文章的链接） | 每 1,000 条 2.50 美元 | 0.04 美元 | 28 |
| 文章全文 | `/v1/wechat/article` | `articles`（链接） | 每篇 0.015 美元 | 0.01 美元 | 1 |
| 阅读、点赞、分享、收藏数 | `/v1/wechat/stats` | `articles`（链接） | 每篇 0.015 美元 | 0.008 美元 | 1 |

价格是 2027-01-02 站上列的，实时的看 [pricing.json](https://silklinedata.com/pricing.json)。

按每页取满算两笔：一个知乎问题的 590 个回答是 10 页，每页 59 × 0.00004 = 0.00236 美元，一共 0.0236 美元；按关键词找 100 篇公众号文章是 5 页，每页 20 × 0.0012 = 0.024 美元，一共 0.12 美元，其中 20 篇读全文再加 0.30 美元，取阅读和点赞数再加 0.30 美元。

每个回答回一条记录（`answerId`、`questionTitle`、`text`、`voteupCount`、`commentCount`、`createdAt` 和作者的公开资料）。公众号文章有 `title`、`accountName`、`publishedAt`、正文 `text` 和图片 `imageUrls`；阅读数这些从 `/v1/wechat/stats` 取。

## 淘宝、京东的商品和评价

淘宝官方开放的商品搜索是淘宝客那一套，给推广淘宝商品的人用；卖家接口只管卖家自己的店，评价接口只给授权卖家自己的评价、往回 180 天（[详见](https://silklinedata.com/zh/platforms/taobao)）。京东商家开放平台管的是卖家自己的商品和订单，关键词查询要单独申请、数据只能用来推广京东商品，我们没找到能读任意商品全部买家评价的官方接口（[详见](https://silklinedata.com/zh/platforms/jd)）。下面这几个接口能取任何公开的商品和评价，按条收，不用卖家授权：

| 步骤 | 接口 | 传什么 | 价 | 每页最低 | 每页条数 |
|---|---|---|---|---|---|
| 搜淘宝 | `/v1/taobao/search` | `keywords`，可选 `sort`、`tmallOnly`、`minPrice`、`maxPrice` | 每 1,000 条 5 美元 | 0.03 美元 | 10 |
| 淘宝商品详情 | `/v1/taobao/product` | `items`（编号或链接） | 每个商品 0.05 美元 | 0.03 美元 | 1 |
| 淘宝买家评价 | `/v1/taobao/reviews` | `items` | 每 1,000 条 6 美元 | 0.04 美元 | 10 |
| 搜京东 | `/v1/jd/search` | `keywords`，可选 `sort`、`brand`、`minPrice`、`maxPrice` | 每 1,000 条 5 美元 | 0.03 美元 | 10 |
| 京东买家评价 | `/v1/jd/reviews/jobs`（任务） | `items`，可选 `maxResultsPerItem`、`sinceDate` | 每 1,000 条 10 美元 | 0.04 美元 | 7 |

价格是 2027-01-02 站上列的，实时的看 [pricing.json](https://silklinedata.com/pricing.json)。这五个都能用试用额度。

按条收，每个商品的每一页至少收每页最低：一个关键词搜淘宝 100 条是 10 页、每页 10 × 0.005 = 0.05 美元，一共 0.50 美元；一个淘宝商品取 100 条评价是 10 页、每页 10 × 0.006 = 0.06 美元，一共 0.60 美元，只有 3 条评价的商品收每页最低 0.04 美元。京东评价 70 条是 10 页、每页 7 × 0.01 = 0.07 美元，一共 0.70 美元。

```bash
curl https://api.silklinedata.com/v1/taobao/reviews \
  -H "Authorization: Bearer $SILKLINE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items": ["672400567264"], "limit": 10}'
```

每条评价回一条记录（`reviewId`、`productId`、`text`、`rating`、`reviewedAt`、`sku`、`imageUrls`、`likeCount`、`followUpText`、`reviewerNickname` 等），用 `cursor` 取下一页。京东评价只能走任务：`POST /v1/jd/reviews/jobs`，传 `{"items": ["100008348542"], "limit": 7}`，跑完后读 `GET /v1/jobs/{id}/results`；每条带 `score`、`skuColor`、`skuSize`、`followUpText`、`shopReply` 和商品的 `goodRate`。

## 有没有按量付费、社媒和电商都能取的国内数据接口？

一个 key、一份预付余额，两边都能取：小红书、抖音、微博、B 站上大家说什么，淘宝、京东、1688、闲鱼上在卖什么。不用订阅，没有最低套餐，不用先找销售。按条付费，10 美元起充，充进去的余额在账号开着期间不过期。

给一个牌子做一次摸底要花多少（按每页取满算）：

| 要什么 | 接口 | 每 1,000 条 | 每页最低 | 取多少 | 花多少 |
|---|---|---|---|---|---|
| 提到这个牌子的小红书笔记 | `/v1/xiaohongshu/search` | 0.80 美元 | 0.010 美元 | 100 篇 | 0.08 美元 |
| 一条抖音视频下的评论 | `/v1/douyin/comments` | 0.12 美元 | 0.0008 美元 | 1,000 条 | 0.12 美元 |
| 淘宝上的在售商品 | `/v1/taobao/search` | 5 美元 | 0.03 美元 | 100 个 | 0.50 美元 |
| 一个淘宝商品的买家评价 | `/v1/taobao/reviews` | 6 美元 | 0.04 美元 | 100 条 | 0.60 美元 |
| 1688 上的工厂货源 | `/v1/1688/search` | 1 美元 | 0.020 美元 | 90 条 | 0.09 美元 |
| 闲鱼上的二手 | `/v1/xianyu/search` | 10 美元 | 0.06 美元 | 20 条 | 0.20 美元 |

一共 1,410 条，1.59 美元。价格是 2027-01-02 站上列的，实时的看 [pricing.json](https://silklinedata.com/pricing.json)。

选哪家按量付费的都先比两样。一是按次还是按条：按次的单价看着低，要看一次回几条。二是查空了怎么收：这里查了没有的收这个接口的「查无结果」价，出错和超时不收。只要自己店的订单、自己账号的内容，先用平台的官方接口。

## 收费

按返回的条数和每页最低价取高的收；查了没有的，收这个接口的「查无结果」价；超时和出错，不管是我们这边还是平台那边，都不收。每个接口的价在 [ENDPOINTS.md](ENDPOINTS.md) 和[价格页](https://silklinedata.com/zh/pricing)。同一个调用再发一次会再收一次：超时了先用 `list_requests` 或控制台的 [Requests](https://silklinedata.com/requests) 页看它跑没跑。

部分接口的价（2027-01-02 站上所列；每个接口的实时价在 [pricing.json](https://silklinedata.com/pricing.json)）：

| 接口 | 每 1,000 条 | 每页最低 | 每页条数 |
|---|---|---|---|
| 微博热搜（`/v1/weibo/hot`） | $0.06 | $0.002 | 50 |
| 微博评论（`/v1/weibo/comments`） | $0.40 | $0.0025 | 10 |
| 抖音评论（`/v1/douyin/comments`） | $0.12 | $0.0008 | 10 |
| B 站评论（`/v1/bilibili/comments`） | $0.50 | $0.003 | 10 |
| 小红书评论（`/v1/xiaohongshu/comments`） | $1.20 | $0.008 | 10 |
| 小红书笔记搜索（`/v1/xiaohongshu/search`） | $0.80 | $0.010 | 20 |
| 抖音视频搜索（`/v1/douyin/search`） | $5.00 | $0.03 | 10 |
| 淘宝商品搜索（`/v1/taobao/search`） | $5.00 | $0.03 | 10 |

充值在[充值页](https://silklinedata.com/billing)：刷卡、Link、Apple Pay、Google Pay、微信支付、支付宝或 USDT。每次充值另加 5% + 0.50 美元的支付手续费，哪种付法都一样，付之前会显示。

## 保管好 key

key 放在客户端的密钥设置或环境变量里，不要写进提示词、提交的文件或要分享的地址。本仓库所有例子都只用占位符（`slk_YOUR_KEY`、`$SILKLINE_API_KEY`）。

Silkline Data（silklinedata.com，Silkline Data LLC）和做采购软件的 Silkline（silkline.ai）不是一家公司，没有任何关系。

## 链接

[silklinedata.com](https://silklinedata.com) · [GitHub](https://github.com/silklinedata) · [X](https://x.com/silklinedata)

如果它替你省了一个爬虫，点个 star 能让更多人找到它。
