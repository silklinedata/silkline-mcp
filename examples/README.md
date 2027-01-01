# Examples

## Before you have a key: one free call

```bash
curl https://api.silklinedata.com/v1/demo/weibo/hot
```

No sign-up and no key. It returns five records from Weibo hot search, cached; `meta.fetched_at` says when they were fetched and `meta.charged_usd` is zero. The first two records of a real answer (fetched 2026-12-12 03:17 UTC, `url` fields shortened):

```json
{
  "data": [
    {"type": "hot", "rank": 1, "keyword": "网友喊话茶百道下架苹果糖", "hotness": 1108801, "label": "热", "url": "https://s.weibo.com/weibo?q=…"},
    {"type": "hot", "rank": 2, "keyword": "六级", "hotness": 829099, "label": "沸", "url": "https://s.weibo.com/weibo?q=…"}
  ],
  "meta": {
    "demo": true, "endpoint": "weibo/hot", "records": 5,
    "fetched_at": "2026-12-12T03:17:38Z", "charged_usd": "0.000000",
    "keyword_en": ["Netizens call on ChaPanda to pull its candied apples", "CET-6 (College English Test Band 6)", "…"]
  }
}
```

The full list, live, is the `weibo/hot` endpoint with your key; its price per record and every field are on [silklinedata.com/endpoints/weibo/hot](https://silklinedata.com/endpoints/weibo/hot).

## Scripts

All three call the REST API with your key (`export SILKLINE_API_KEY=slk_...`) and need only Python 3.9+.

### export_csv.py

One endpoint to a CSV, page by page, stopping at a record count or before the next call could pass a spending cap.

```bash
python3 examples/export_csv.py xiaohongshu/search '{"keyword": "露营装备"}' --records 150 --max-usd 0.30 --out camping.csv
```

A real run (2026-12-07): `142 records to camping.csv (0 duplicates removed); stopped: the next page could pass --max-usd 0.3; charged 0.1818 USD`.

### compare_platforms.py

One keyword on Xiaohongshu, Douyin and Weibo: a table on the screen and every post in one CSV.

```bash
python3 examples/compare_platforms.py 瑞幸 --per-platform 10 --out luckin.csv
```

A real run (2026-12-07):

| Platform | Posts | Median likes | Top post | Likes |
|---|---|---|---|---|
| Xiaohongshu | 10 | 1 | 瑞幸上班，停售了严重吗？ | 52 |
| Douyin | 10 | 644.5 | 咖啡奶茶大变局：有瑞幸就够了？ | 87219 |
| Weibo | 10 | 73 | #瑞幸联名原神# … | 12913 |

`30 posts to luckin.csv; charged 0.0675 USD`

### douyin_comments.py

The comments and replies under one public Douyin video, each reply below the comment it answers, in one CSV. It runs as a job, so one command covers up to 10,000 records.

```bash
python3 examples/douyin_comments.py https://www.douyin.com/video/7652213670639231729 --limit 2000 --out comments.csv
```

At $0.12 per 1,000 records (2027-01-01), 2,000 records in full pages cost $0.24. Columns: `commentId`, `parentCommentId`, `createdAt`, `likeCount`, `replyCount`, `isPinned`, `text`.

Prices change over time; each run prints what it was charged.
