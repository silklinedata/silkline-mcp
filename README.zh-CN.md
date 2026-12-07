# Silkline MCP

**数据不再是你的 AI 的上限。**

让 Claude Code、Codex、Cursor 这类 AI 助手直接取小红书笔记、抖音评论、微博热搜、淘宝商品等公开数据：34 个平台、300 多个接口，一个托管的 MCP 服务器，按条收费，不用装任何东西，不用订阅。

[English](README.md) · [拿 key](https://silklinedata.com/keys) · [全部接口](ENDPOINTS.md) · [价格](https://silklinedata.com/zh/pricing)

## 安装

### 装插件（MCP 服务器加四个技能）

| 客户端 | 命令 |
|---|---|
| Claude Code | `claude plugin marketplace add silklinedata/silkline-mcp`，再 `claude plugin install silkline@silkline`，它会问一次 key |
| Codex | `codex plugin marketplace add silklinedata/silkline-mcp`，再 `codex plugin add silkline@silkline`；在 Codex 运行的环境里 `export SILKLINE_API_KEY=slk_...` |
| Cursor | 插件清单在 [`.cursor-plugin/`](.cursor-plugin/)。上 Cursor 插件市场之前，先按普通 MCP 服务器接：[clients/cursor.md](clients/cursor.md) |

### 只接 MCP 服务器

地址 `https://api.silklinedata.com/mcp`（Streamable HTTP），请求头 `Authorization: Bearer slk_...`。各客户端的写法在 [clients/](clients/)；claude.ai 和 Claude Desktop 加自定义连接器 `https://api.silklinedata.com/mcp/connect`，它会让你登录、点同意，key 自动建好。想让 AI 自己装：让它读 [llms-install.md](llms-install.md)。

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

## 示例

[`examples/`](examples/) 里两个只用 Python 标准库的脚本：`export_csv.py` 把一个接口翻页导成 CSV，到条数或花费上限就停；`compare_platforms.py` 同一个关键词在三个平台各搜一次，出一张表和一个 CSV。两个都在 2026-12-07 用真实数据跑过，结果写在 [examples/README.md](examples/README.md)。

## 收费

按返回的条数收；条数少或没有时，每页最多收这个接口的每页最低价；我们这边的错误和超时不收。每个接口的价在 [ENDPOINTS.md](ENDPOINTS.md) 和[价格页](https://silklinedata.com/zh/pricing)。同一个调用再发一次会再收一次：超时了先用 `list_requests` 或控制台的 [Requests](https://silklinedata.com/requests) 页看它跑没跑。

## 保管好 key

key 放在客户端的密钥设置或环境变量里，不要写进提示词、提交的文件或要分享的地址。本仓库所有例子都只用占位符（`slk_YOUR_KEY`、`$SILKLINE_API_KEY`）。
