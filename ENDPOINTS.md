# Endpoints

335 endpoints on 35 platforms, as listed on 2026-12-09. The live list, with every parameter, is what the `search_endpoints` tool returns and what [silklinedata.com/pricing](https://silklinedata.com/pricing) shows; when this file and the live list differ, the live list is right.

Call any of them through the MCP server with `call_endpoint` and the endpoint id, for example `{"endpoint": "xiaohongshu/search", "params": {"keyword": "coffee"}}`.

**Price** is per record returned. **Min / page** is the most a page of results can be charged when it returns few records or none: possibly less, never more. Errors and timeouts on our side are not charged.

| Platform | Endpoints |
|---|---:|
| [Douyin](#douyin) | 25 |
| [Weibo](#weibo) | 23 |
| [WeChat](#wechat) | 20 |
| [TikTok](#tiktok) | 19 |
| [Zhihu](#zhihu) | 19 |
| [Douyin Analytics](#douyin-analytics) | 18 |
| [Instagram](#instagram) | 18 |
| [Bilibili](#bilibili) | 17 |
| [Xiaohongshu (RedNote)](#xiaohongshu-rednote) | 17 |
| [X (Twitter)](#x-twitter) | 16 |
| [Xingtu (Douyin)](#xingtu-douyin) | 16 |
| [YouTube](#youtube) | 13 |
| [Pugongying (Xiaohongshu)](#pugongying-xiaohongshu) | 9 |
| [Huahuo](#huahuo) | 8 |
| [JD.com](#jdcom) | 8 |
| [Kuaishou](#kuaishou) | 8 |
| [Reddit](#reddit) | 8 |
| [TikTok Creative Center](#tiktok-creative-center) | 8 |
| [Lemon8](#lemon8) | 7 |
| [Threads](#threads) | 7 |
| [TikTok Shop](#tiktok-shop) | 7 |
| [Taobao](#taobao) | 6 |
| [1688](#1688) | 5 |
| [Douban](#douban) | 5 |
| [Amazon](#amazon) | 4 |
| [Douyin Shop](#douyin-shop) | 4 |
| [TikTok LIVE](#tiktok-live) | 4 |
| [Telegram](#telegram) | 3 |
| [Toutiao](#toutiao) | 3 |
| [Youku](#youku) | 3 |
| [IMDb](#imdb) | 2 |
| [WeChat Index](#wechat-index) | 2 |
| [AliExpress](#aliexpress) | 1 |
| [China web search](#china-web-search) | 1 |
| [Xianyu](#xianyu) | 1 |

## Douyin

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `douyin-comments/comments` | **Video comments**. Send Douyin video URLs, share links or IDs; get each video's comments with text, likes, reply count and time. | $0.00012 | $0.0008 | yes |
| `douyin-hot-search/hot` | **Hot search list**. No input needed; get the live Douyin hot search board with rank, topic, heat value, view count and video count. | $0.00005 | $0.0015 | yes |
| `douyin-profile/profile` | **Account profile**. Send Douyin profile URLs, share links or sec_uid values; get each creator's nickname, bio, followers, following, total likes, video count and IP location. | $0.003 per profile record | $0.002 | no |
| `douyin-search/search` | **Search videos by keyword**. Send a keyword; get matching videos with caption, hashtags, engagement counts, the author with IP location, music and cover and video URLs. | $0.003 | $0.02 | yes |
| `douyin-video/video` | **Video details**. Send Douyin video links or IDs; get each video's caption, hashtags, engagement counts, duration, publish time, author, music, cover and video link. | $0.0025 per detail record | $0.0015 | no |
| `douyin/board` | **Extended boards**. Pick a trend board and time window; get its ranked rows, such as hot or low-fan-hit videos, topics, hot spots, search words, accounts, sounds and brands. | $0.00025 per list row<br>$0.00025 per record | $0.0015 | yes |
| `douyin/comments` | **Video comments**. Send video links or IDs; get each video's comments with text, likes, reply count, time and the commenter's public profile. | $0.00015 | $0.0008 | yes |
| `douyin/creator` | **Creator's videos**. Send profile links or sec_uid values; get each creator's videos, newest first, with engagement counts, hashtags, music and author data. | $0.00025 | $0.0015 | yes |
| `douyin/danmaku` | **Video danmaku**. Send video links or IDs; get each video's danmaku (scrolling live comments) with text, time into the video, likes and sender ID. | $0.002 per list row | $0.006 | yes |
| `douyin/experienceSearch` | **Experience search by keyword**. Send a keyword; get videos and image posts from Douyin's experience search tab, with engagement counts, hashtags, music and author data. | $0.003 | $0.015 | yes |
| `douyin/feed` | **Recommendation feed**. Pick a recommendation channel; get its fresh recommended videos (or recommended short-drama series) with engagement counts and author data. | $0.00015 | $0.0015 | yes |
| `douyin/followers` | **Creator's followers**. Send profile links or sec_uid values; get the accounts that follow each creator, each with nickname, follower counts, bio and location. | $0.0004 | $0.002 | yes |
| `douyin/hashtag` | **Hashtag videos**. Send hashtag IDs or links; get the videos posted under each hashtag with engagement counts, music and author data. | $0.00025 per record<br>$0.00025 per detail record | $0.0015 | yes |
| `douyin/hashtagSearch` | **Search hashtags by keyword**. Send a keyword; get matching hashtags with their ID, participant count and view count. | $0.002 | $0.015 | yes |
| `douyin/homeFeed` | **Home recommendation feed**. No input needed; get fresh videos from Douyin's home recommendation feed with engagement counts, hashtags, music and author data. | $0.0015 | $0.003 | yes |
| `douyin/hot` | **Hot search board**. No input needed; get the live Douyin hot search board with rank, topic, heat value, view count and video count. | $0.00025 per list row | $0.0015 | yes |
| `douyin/mix` | **Video collection (mix)**. Send collection links or IDs; get each collection's detail record and its videos, numbered by episode. | $0.0025 per detail record<br>$0.0025 per record | $0.0015 | yes |
| `douyin/music` | **Videos using a sound**. Send sound links or IDs; get the videos that use each sound, with engagement counts, hashtags and author data. | $0.0004 per record<br>$0.0004 per detail record | $0.0025 | yes |
| `douyin/musicSearch` | **Search sounds by keyword**. Send a keyword; get matching sounds with author, length and the number of videos made with them. | $0.003 | $0.015 | yes |
| `douyin/profile` | **Creator profiles**. Send profile links, sec_uid values or Douyin IDs; get each profile's nickname, followers, likes received, video count, bio, location and verification. | $0.003 per profile record | $0.002 | no |
| `douyin/related` | **Videos related to a video**. Send video links or IDs; get videos related to each video, with engagement counts, hashtags and author data. | $0.0004 | $0.0008 | yes |
| `douyin/search` | **Search videos by keyword**. Send a keyword; get matching videos with engagement counts, hashtags, music, author data, cover and video links. | $0.005 | $0.03 | no |
| `douyin/series` | **Short-drama series**. Send short-drama series IDs; get each series' detail record and its numbered episodes. | $0.0025 per detail record<br>$0.0025 per record | $0.0015 | yes |
| `douyin/users` | **Search creators by keyword**. Send a keyword; get matching creator accounts with nickname, followers, likes received, video count and category. | $0.00025 | $0.0015 | yes |
| `douyin/video` | **Video details**. Send video links or IDs; get each video's caption, hashtags, engagement counts, duration, publish time, author, music, cover and video link. | $0.0025 per detail record | $0.0015 | no |

## Weibo

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `weibo/advancedSearch` | **Advanced post search (date range)**. Send a keyword and an optional date range; get matching Weibo posts with text, author, source, counts, image and video flags and link. | $0.0004 | $0.002 | yes |
| `weibo/comments` | **Post comments**. Send post links or IDs; get each post's comments with text, likes, reply count, time and the commenter's public profile. | $0.0004 | $0.0025 | yes |
| `weibo/following` | **User following (public list)**. Send user IDs or profile links; get the accounts each user follows, newest first, with public profile fields such as followers and verification. | $0.00025 | $0.0015 | yes |
| `weibo/homeFeed` | **Home recommendation feed (app)**. No input needed; get posts from Weibo's app home recommendation feed with text, author, counts and publish time, promoted posts left out. | $0.0005 | $0.0015 | yes |
| `weibo/hot` | **Trending list (hot search)**. No input needed; get the current Weibo hot search list with rank, keyword, heat value, label and link. | $0.00005 | $0.0015 | yes |
| `weibo/likes` | **People who reacted to a post**. Send post links or IDs; get the people who reacted to each post (about 50 per post) with reaction type and public profile. | $0.0004 | $0.0012 | yes |
| `weibo/picSearch` | **Search pictures by keyword**. Send a keyword; get matching pictures with full-size and small image links, post text and ID, author and time. | $0.0008 | $0.0015 | yes |
| `weibo/post` | **Post details**. Send post links or IDs; get each post's text, author, likes, comments, reposts, publish time, video fields and link. | $0.0025 | $0.0015 | no |
| `weibo/rankings` | **Ranking lists (posts or topics)**. Pick a ranking type; get Weibo ranked hot posts or ranked topics with rank, text or keyword, heat and link. | $0.0002 | $0.0012 | yes |
| `weibo/recommendTimeline` | **Home recommendation timeline (web)**. No input needed; get posts from Weibo's web home recommendation timeline with text, author, counts and publish time. | $0.00025 | $0.0015 | yes |
| `weibo/relatedSearches` | **Related search words for a keyword**. Send a keyword; get the search words Weibo suggests for it, each with rank, heat and link. | $0.0002 | $0.0012 | yes |
| `weibo/replies` | **All replies to a comment**. Send comment IDs; get every reply under each comment with text, likes, time and the replier's public profile and IP location. | $0.0005 | $0.0015 | no |
| `weibo/reposts` | **Post reposts**. Send post links or IDs; get each repost with text, the reposter's public profile, IP location, time, counts and link. | $0.00025 | $0.0015 | yes |
| `weibo/search` | **Search posts by keyword**. Send a keyword; get matching Weibo posts with text, author, IP location, likes, comments, reposts, publish time and link. | $0.00025 | $0.0015 | yes |
| `weibo/topicSearch` | **Search topics (hashtags) by keyword**. Send a keyword; get matching topics (hashtags) with name, description, discussion and read counts, cover and link. | $0.0008 | $0.0015 | yes |
| `weibo/user` | **User profile + recent posts**. Send user IDs or profile links; get each profile with nickname, bio, location, verification, followers and post count, plus recent posts. | $0.0003 per profile record<br>$0.0003 per record | $0.003 | yes |
| `weibo/userArticles` | **User's articles (long posts)**. Send user IDs or profile links; get the posts in each user's article tab, with title and link for headline articles. | $0.0008 | $0.0015 | yes |
| `weibo/userPhotos` | **User's photo album**. Send user IDs or profile links; get the photos in each user's album as image links with the post each belongs to. | $0.0008 | $0.0015 | yes |
| `weibo/userSearch` | **Search users by keyword**. Send a keyword; get matching accounts with user ID, nickname, avatar, follower count and link. | $0.00025 | $0.0015 | yes |
| `weibo/userVideos` | **User's videos (with play counts)**. Send user IDs or profile links; get each user's videos with text, play count, likes, length, cover and direct video link. | $0.0006 | $0.0012 | yes |
| `weibo/videoCollections` | **User's video collections**. Send user IDs or profile links; get each user's video collections with name, video count and ID. | $0.0008 | $0.0015 | no |
| `weibo/videoFeed` | **Featured short-video feed**. No input needed; get videos from Weibo's featured short-video feed with text, author, play count, likes, cover and video link. | $0.00025 | $0.0015 | yes |
| `weibo/videoSearch` | **Search video posts by keyword**. Send a keyword; get matching video posts with text, author, source, counts and the direct video link. | $0.0008 | $0.0015 | yes |

## WeChat

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `wechat/account` | **Account's articles**. Send account IDs, WeChat IDs or any article link; get the account's published articles, newest first, with title, link, publish time, cover and read count. | $0.0025 | $0.04 | yes |
| `wechat/accountInfo` | **Official Account profile**. Send an account's biz or one of its article links; get its profile page: account ID, WeChat ID, name, avatar, bio, who runs it, verification, IP location, authorised third-party services and name history. | $0.12 per account info record | $0.08 | no |
| `wechat/accountMenu` | **Official Account's custom menu**. Send account IDs or custom WeChat IDs; get each Official Account's custom menu as a tree of entry names, links and mini programs. | $0.025 per detail record | $0.015 | no |
| `wechat/accountSearch` | **Search Official Accounts by keyword**. Send a keyword; get the Official Accounts whose name or profile matches it, with account ID, WeChat ID, biz, name, avatar and description, 20 to a page. | $0.004 | $0.05 | yes |
| `wechat/article` | **Article full text**. Send article links; get each article's full text, images, title, account name and ID, account bio, IP location and publish time. | $0.015 per detail record | $0.01 | no |
| `wechat/articleComments` | **Article comments**. Send article links; get each article's comments with text, time, likes, reply count and the commenter's name, ID, avatar and IP location. | $0.0025 per comment record | $0.015 | yes |
| `wechat/channelCollectionVideos` | **Channels collection's videos**. Send collection IDs; get the videos in each Channels collection with description, duration, likes, comments, forwards, publish time and export ID. | $0.005 | $0.015 | no |
| `wechat/channelCollections` | **Channels account's collections**. Send Channels usernames or video share links; get each account's collections with name, description, video count, update time and cover. | $0.008 | $0.015 | yes |
| `wechat/channelComments` | **Channels video comments**. Send video share links, export IDs or object IDs; get each Channels video's top-level comments with text, time, likes, reply count and commenter. | $0.0025 | $0.025 | yes |
| `wechat/channelLives` | **Channels account's live replays**. Send Channels usernames or video share links; get the account's live replays with title, stream duration, likes, forwards, publish time and export ID. | $0.005 | $0.015 | no |
| `wechat/channelProfile` | **Channels account profile**. Send Channels usernames or video share links; get each account's public profile with name, avatar, bio, IP location, original-video and live counts. | $0.05 per detail record | $0.03 | no |
| `wechat/channelVideoDetails` | **Channels video details**. Send video share links, export IDs or object IDs; get one record per Channels video with description, duration, likes, comments, forwards and author username. | $0.025 per detail record | $0.015 | no |
| `wechat/channelVideos` | **Channels account's videos**. Send Channels usernames or video share links; get the account's videos with description, duration, likes, comments, favorites, forwards and publish time. | $0.008 | $0.015 | yes |
| `wechat/hotVideos` | **Channels hot videos (monthly ranking)**. Pick a creator category and a sort; get the monthly ranking of Channels hot videos with rank, author, title, plays, likes, comments and shares. | $0.004 | $0.1 | no |
| `wechat/miniProgram` | **Search mini programs by keyword**. Send search keywords; get the mini programs WeChat search finds, with name, description, company, verification flags, usage tag, app ID and rank. | $0.025 per miniprogram record | $0.15 | yes |
| `wechat/principal` | **Account's registered company**. Send account IDs, WeChat IDs or any article link; get each Official Account's registered subject with company name, registration code, verification and province. | $0.3 per principal record | $0.2 | no |
| `wechat/search` | **Search articles by keyword**. Send a keyword and a sort; get matching Official Account articles with title, summary, account name, publish time, cover, link and read count. | $0.0012 | $0.015 | yes |
| `wechat/stats` | **Article read and like counts**. Send article links; get each article's read, like, looking, share, save and comment counts. | $0.015 per stats record | $0.008 | no |
| `wechat/videoSearch` | **Search Channels videos by keyword**. Send a keyword; get matching Channels videos with title, author, duration, favorites, publish time, cover and export ID. | $0.0025 | $0.015 | yes |
| `wechat/viralArticles` | **Viral articles from small accounts (daily ranking)**. Pick a 3, 7 or 30-day window; get the daily ranking of breakout articles from small Official Accounts, with reads, likes, shares, comments and how far each beat its account's usual reads. | $0.0015 | $0.04 | yes |

## TikTok

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `tiktok/aiArticle` | **AI article of a video**. Send video IDs or links; get the AI-written long text TikTok shows for each video: title, summary, article, keywords and Q&A texts. | $0.0025 per detail record | $0.0015 | no |
| `tiktok/comments` | **Comments of a video**. Send video IDs or links; get each video's comments with text, likes and the commenter's public profile, optionally with replies. | $0.0003 per short record | $0.003 | yes |
| `tiktok/explore` | **Explore videos by category**. Send search keywords; get videos from TikTok's explore feed with views, likes, comments, shares, caption, hashtags and author. | $0.0008 per short record | $0.004 | yes |
| `tiktok/followers` | **Followers of a profile**. Send profiles; get each profile's followers with their public profile fields, or search a profile's followers by name. | $0.0001 per short record | $0.003 | yes |
| `tiktok/following` | **Accounts a profile follows**. Send profiles; get the accounts each profile follows with their public profile fields (empty when the account hides the list). | $0.0001 per short record | $0.003 | yes |
| `tiktok/hashtag` | **Videos of a hashtag**. Send hashtags; get the videos listed under each hashtag with views, likes, comments, shares, caption, hashtags and author. | $0.0003 | $0.003 | yes |
| `tiktok/music` | **Videos using a sound**. Send sound IDs or music links; get the videos that use each sound with views, likes, comments, caption and author. | $0.00025 | $0.0015 | yes |
| `tiktok/photoSearch` | **Search photo posts by keyword**. Send search keywords; get the photo posts (slideshows) TikTok finds, as video records with image links, counts and author. | $0.00012 | $0.0015 | yes |
| `tiktok/placeSearch` | **Search places by keyword**. Send search keywords; get the places TikTok finds with name, address, country, coordinates and number of videos. | $0.00025 per short record | $0.0015 | no |
| `tiktok/profile` | **Profile details**. Send profiles; get each profile's counts, bio, link in bio, and country and creation time when shown, plus optional milestones. | $0.0015 per detail record | $0.0008 | no |
| `tiktok/similarUsers` | **Profiles similar to a profile**. Send profiles; get the profiles TikTok recommends as similar to each one, with their public profile fields. | $0.0003 per short record | $0.003 | yes |
| `tiktok/soundSearch` | **Search sounds by keyword**. Send search keywords; get the sounds TikTok finds with ID, title, artist, length, videos made with it and original flag. | $0.00025 per short record<br>$0.00025 per detail record | $0.0015 | yes |
| `tiktok/userPlaylists` | **Videos in a profile's playlists**. Send profiles; get the videos in each profile's public playlists, playlist after playlist, with playlistId and playlistTitle. | $0.0006 per short record | $0.004 | yes |
| `tiktok/userPosts` | **Videos of a profile**. Send profiles; get each profile's latest videos, pinned first, with views, likes, comments, shares, caption and hashtags. | $0.00025 | $0.0015 | yes |
| `tiktok/userReposts` | **Videos a profile reposted**. Send profiles; get the videos each public profile reposted, with views, likes, comments, caption and the original author. | $0.0004 per short record | $0.003 | yes |
| `tiktok/userSearch` | **Search profiles by keyword**. Send search keywords; get matching profiles with handle, name, ID, follower, following, video and like counts, and verified flag. | $0.00025 per detail record | $0.0015 | yes |
| `tiktok/userSounds` | **Sounds of a profile**. Send profiles; get the sounds each profile has made or published with ID, title, artist, length and videos made with it. | $0.0008 per short record | $0.003 | yes |
| `tiktok/videoAnalytics` | **Video analytics**. Send video IDs or links; get views, likes, comments and saves for the last 14 days with totals and frequent comment phrases. | $0.015 per detail record<br>$0.03 per fake-view check | $0.008 | no |
| `tiktok/videoDetail` | **Video details**. Send video IDs or links; get one record per video with views, likes, comments, shares, caption, author, isAiGenerated and repostCount. | $0.0025 per detail record | $0.0015 | no |

## Zhihu

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `zhihu/aiSearch` | **Zhihu AI answer to a question**. Send a question; get Zhihu's AI answer to it in Markdown, with the follow-up questions Zhihu suggests. | $0.012 per answer record | $0.008 | no |
| `zhihu/column` | **Articles of columns**. Send column links or IDs; get each column's articles with title, text, upvotes, comment count, time and author. | $0.00025 | $0.0015 | yes |
| `zhihu/comments` | **Comments of answers or pins**. Send answer links, IDs or pin links; get each item's comments with text, likes, reply count, time, IP location and the commenter's profile. | $0.00025 | $0.0015 | yes |
| `zhihu/detail` | **Full text of answers, articles and pins**. Send answer, article or pin links; get the full text of each with upvotes, comment count, time and author details. | $0.0025 | $0.0015 | no |
| `zhihu/followers` | **Followers of users**. Send profile links or names; get each account's followers as user records with headline, follower count and IP location. | $0.0008 | $0.0015 | yes |
| `zhihu/following` | **Accounts users follow**. Send profile links or names; get the accounts each user follows as user records with headline, follower count and IP location. | $0.0008 | $0.0015 | yes |
| `zhihu/homeFeed` | **Recommended home feed**. No input needed; get the recommended answers, articles and pins of Zhihu's home feed with text, upvotes and author details. | $0.0005 | $0.0015 | yes |
| `zhihu/hot` | **Hot list**. No input needed; get Zhihu's hot list of questions with rank, heat, answer count and follower count. | $0.0002 | $0.0012 | yes |
| `zhihu/question` | **All answers of questions**. Send question links or IDs; get all answers of each question with full text, upvotes, comment count, time and author. | $0.00004 | $0.0015 | yes |
| `zhihu/recommendedFollowees` | **Accounts Zhihu suggests to follow**. No input needed; get the accounts Zhihu suggests to follow, with headline, follower count and the recommendation reason. | $0.00025 | $0.0015 | yes |
| `zhihu/relatedArticles` | **Articles related to an article**. Send article links or IDs; get the articles Zhihu recommends next to each one, with title, excerpt, upvotes and author. | $0.00015 | $0.001 | yes |
| `zhihu/replies` | **Replies to comments**. Send comment IDs; get all replies under each comment with text, likes, time, IP location and the replier's profile. | $0.0008 | $0.0015 | yes |
| `zhihu/saltSearch` | **Paid-column (Salt) content search**. Send a keyword; get matching paid-column (Salt) chapters and stories with title, excerpt, author, source column and topics. | $0.00025 | $0.0015 | yes |
| `zhihu/search` | **Search by keyword (answers, articles, pins, users, topics, columns, videos, ebooks, papers)**. Send a keyword and a result type; get matching answers, articles, pins, users, topics, columns, videos, ebooks or papers. | $0.00015 | $0.0015 | yes |
| `zhihu/suggest` | **Search completions of a keyword**. Send a keyword; get the search completions Zhihu offers for it, ranked. | $0.00012 | $0.0008 | no |
| `zhihu/trendingSearches` | **Search words: preset and discovery**. No input needed; get the words Zhihu pre-fills in its search box and the discovery words under it, with rank and label. | $0.00025 | $0.0015 | yes |
| `zhihu/user` | **User profiles**. Send profile links or names; get one profile per user with headline, follower count, answers, articles and IP location. | $0.0025 | $0.0015 | no |
| `zhihu/userContent` | **A user's answers, articles, pins or followed items**. Send profile links or names and a content type; get a user's answers, articles or pins with full text, or the items the user follows. | $0.0004 | $0.002 | yes |
| `zhihu/userIncludedArticles` | **Articles a user is included in**. Send profile links or names; get the articles included in each account's collection of featured articles. | $0.0012 | $0.0015 | no |

## Douyin Analytics

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `douyin-analytics/accountInsight` | **Account insight (followers, audience, interests)**. Send Douyin profile links or sec_uid values; get each account's follower change, post performance against peers and follower profile by gender, age and province. | $0.02 per analysis record | $0.012 | no |
| `douyin-analytics/categoryInsight` | **Category insight (keywords, topics, trends)**. Send content categories; get each category's last full week: top keywords and topics, publishing, interaction and consumption trends. | $0.015 per analysis record | $0.008 | no |
| `douyin-analytics/creatorActivities` | **Creator center activities**. Get the creator center's platform activities running in the coming days, one record per activity. | $0.00025 per list row | $0.0015 | yes |
| `douyin-analytics/creatorCompare` | **Creator comparison (period gains and averages, by user ID)**. Send Douyin user IDs; get what each creator gained in the last 7 or 30 days (likes, comments, shares, new followers, posts) and the growth rates. | $0.0025 per analysis record | $0.0015 | no |
| `douyin-analytics/creatorCourseList` | **Creator courses by category**. Send a course category number; get that creator-center category's courses, newest, most popular or recommended first. | $0.00025 per list row | $0.0015 | yes |
| `douyin-analytics/creatorCourses` | **Creator courses (hot)**. Get the creator center's hot courses across all categories, one record per course. | $0.00025 per list row | $0.0015 | yes |
| `douyin-analytics/creatorIndex` | **Creator index (averages, audience, best videos)**. Send Douyin user IDs, sec_uid values, links or names; get each creator's weekly and monthly averages, follower profile and best videos. | $0.008 per analysis record | $0.005 | no |
| `douyin-analytics/hotTopics` | **Hot topics and trending words**. Choose a list; get live hot topics, rising topics, popular keywords, trending words, topic search results or the videos under a hot topic. | $0.00025 per list row | $0.0015 | yes |
| `douyin-analytics/indexVideos` | **Videos for a keyword (with hit flags)**. Send Chinese keywords; get videos per keyword with index values and hit flags such as low-follower hit and high like rate. | $0.0005 per list row | $0.0015 | yes |
| `douyin-analytics/keywordAudience` | **Keyword audience (who searches it)**. Send Chinese keywords; get who searches each keyword, broken down by age, gender, province and more. | $0.0025 per analysis record | $0.0015 | no |
| `douyin-analytics/keywordSuggestions` | **Keyword suggestions**. Send Chinese keywords; get search-box suggestions, matching trending videos or matching topics for each keyword. | $0.002 per list row<br>$0.002 per analysis record | $0.006 | yes |
| `douyin-analytics/keywordTrend` | **Keyword trend (heat index)**. Send Chinese keywords; get each keyword's daily content and search index, averages against the previous period and last year, and peak videos. | $0.005 per analysis record | $0.006 | no |
| `douyin-analytics/relatedWords` | **Related words**. Send Chinese keywords; get words related to each keyword through video content and through searches, for the last full week. | $0.0005 per list row | $0.0015 | yes |
| `douyin-analytics/reportDetail` | **Report detail (text, file, page images)**. Send report IDs; get each report's title, publisher, summary, keywords, visits, downloads, file link and page images. | $0.0025 per analysis record | $0.0015 | no |
| `douyin-analytics/reportRecommendations` | **Report recommendations (related reports)**. Send report IDs; get the reports recommended next to each report, about 4 per report. | $0.0006 per list row | $0.0015 | yes |
| `douyin-analytics/reports` | **Trend reports**. Optionally send keywords; get trend reports from the index service, or the recommended ones when no keyword is given. | $0.0006 per list row | $0.0015 | no |
| `douyin-analytics/similarCreators` | **Similar creators**. Send Douyin user IDs, sec_uid values, links or names; get up to 20 similar creators per input. | $0.0005 per list row | $0.0015 | yes |
| `douyin-analytics/videoInsight` | **Video insight (performance, audience, comments)**. Send Douyin video links or IDs; get each video's plays and engagement, daily performance with benchmarks, viewer profile and comment word cloud. | $0.02 per analysis record | $0.012 | no |

## Instagram

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `instagram/aboutAccount` | **About this account (country, joined, verified)**. Send usernames; get one record per account from Instagram's About this account panel: country, the month it joined and was verified, and how many usernames it had before. | $0.005 per about account record | $0.003 | no |
| `instagram/audioPosts` | **Reels using an audio**. Send audio IDs or links; get the Reels that use each audio with caption, counts, owner and video link. | $0.0005 | $0.003 | yes |
| `instagram/comments` | **Comments of a post**. Send post or Reel links; get each post's comments with text, likes, reply count, time and the commenter's public profile. | $0.0005 | $0.003 | yes |
| `instagram/explore` | **Explore category posts**. Send explore category names or IDs; get the posts Instagram's explore page shows for each category, about 10 to 13 per category. | $0.00025 | $0.0015 | yes |
| `instagram/followers` | **Followers or following**. Send usernames; get the accounts that follow each profile, or that it follows, with username, full name, verified and private flags. | $0.0005 per user record | $0.003 | no |
| `instagram/hashtagPosts` | **Posts of a hashtag**. Send hashtags; get the top posts, latest posts or Reels under each hashtag with caption, counts and owner. | $0.0006 | $0.004 | yes |
| `instagram/locationInfo` | **Location details**. Send location IDs or links; get one record per location with name, category, address, coordinates, phone and number of posts tagged there. | $0.0025 | $0.0015 | no |
| `instagram/locationPosts` | **Posts at a location**. Send location IDs or links; get the posts tagged at each location with caption, counts, owner and media links. | $0.0005 | $0.003 | yes |
| `instagram/postDetails` | **Post details**. Send post or Reel links; get one full record per post with caption, hashtags, likes, comments, plays, owner and media links. | $0.003 per post detail record | $0.002 | no |
| `instagram/postLikers` | **Accounts that liked a post**. Send post or Reel links; get the accounts that liked each post, as many as Instagram lists, with username, full name and verified flag. | $0.00025 per user record | $0.0015 | yes |
| `instagram/profiles` | **Profile details**. Send usernames; get one full profile per account with bio, links, follower, following and post counts, business details and latest posts. | $0.0015 | $0.001 | no |
| `instagram/search` | **Search accounts, posts, hashtags and places**. Send keywords and a search type; get matching accounts, posts, Reels, hashtags, locations or audios, or places near a coordinate pair. | $0.0005 | $0.003 | yes |
| `instagram/similarAccounts` | **Similar accounts**. Send usernames; get the accounts Instagram suggests as similar, with username, full name and verified flag. | $0.00006 per user record | $0.003 | yes |
| `instagram/stories` | **Stories and highlights**. Send usernames; get current stories, the highlight reels, or the stories inside each highlight reel, with media links and times. | $0.002 | $0.004 | no |
| `instagram/taggedPosts` | **Posts a profile is tagged in**. Send usernames; get the posts each profile is tagged in with caption, counts, owner and media links. | $0.0005 | $0.003 | yes |
| `instagram/userPosts` | **Posts of a profile**. Send usernames; get the latest posts of each public profile, pinned first, with caption, hashtags, counts and media links. | $0.0005 | $0.003 | yes |
| `instagram/userReels` | **Reels of a profile**. Send usernames; get the Reels of each profile with caption, play and like counts, duration and video link. | $0.0005 | $0.003 | yes |
| `instagram/userReposts` | **Posts a profile reposted**. Send usernames; get the posts and Reels each profile reposted, as the original posts with their owners. | $0.0008 | $0.003 | yes |

## Bilibili

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `bilibili/bangumiFeed` | **Bangumi tab: anime recommendations (no input needed)**. No input needed; get the shows on the bangumi (anime) tab with title, type, section, views, followers and play-page link. | $0.00025 | $0.0015 | yes |
| `bilibili/cinemaFeed` | **Cinema tab: films, documentaries, TV (no input needed)**. No input needed; get the shows and films on the cinema tab with title, type, section, views, followers and play-page link. | $0.00025 | $0.0015 | yes |
| `bilibili/comments` | **Video comments**. Send video links or BV IDs; get each video's comments with text, likes, reply count, time and the commenter's public profile. | $0.0005 | $0.003 | yes |
| `bilibili/creator/jobs` | **Creator profile + recent videos**. Send UIDs or profile links; get each creator's profile with followers, total views and likes, plus recent videos. Runs as a job only (POST /v1/{tool}/{mode} answers 409 use_jobs). | $0.002 per profile record<br>$0.002 per record | $0.0025 | no |
| `bilibili/danmaku` | **Video danmaku (on-screen comments)**. Send video links or BV IDs; get danmaku with text, position in the video, sent time, colour and display mode, up to 1,200 per video. | $0.0003 | $0.003 | yes |
| `bilibili/dynamicDetail` | **Single dynamic (post) by ID or link**. Send dynamic IDs or links; get one record per dynamic with text, images, type, time, likes, comments, shares and linked video. | $0.006 | $0.004 | no |
| `bilibili/dynamics/jobs` | **Creator dynamics (posts, newest first)**. Send UIDs or profile links; get each creator's dynamics, newest first, with text, images, type, time, likes, comments and shares. Runs as a job only (POST /v1/{tool}/{mode} answers 409 use_jobs). | $0.0015 | $0.005 | no |
| `bilibili/favorites` | **Creator's public favourite folders (videos)**. Send UIDs or profile links; get the videos in each creator's public favourite folders with video fields, folder and save time. | $0.0015 | $0.003 | yes |
| `bilibili/homeFeed` | **Home recommended videos (no input needed)**. No input needed; get the home recommended videos with title, author, views, danmaku count, duration, category and link. | $0.001 | $0.003 | yes |
| `bilibili/hotSearch` | **Trending search words (no input needed)**. No input needed; get the trending search board with rank, keyword, heat score and search link. | $0.0008 | $0.0015 | yes |
| `bilibili/liveRoom` | **Live room status (title, viewers, live or not)**. Send room IDs or links; get one record per live room with live status, title, viewers, followers, category and start time. | $0.0025 | $0.0015 | no |
| `bilibili/liveStreamers/jobs` | **Streamers live now in a live area (by area ID)**. Send a live area ID; get the streamers live now in it with room title, viewers, cover and streamer. Runs as a job only (POST /v1/{tool}/{mode} answers 409 use_jobs). | $0.00012 | $0.0015 | no |
| `bilibili/popular` | **Popular videos feed (no input needed)**. No input needed; get the current popular videos feed with title, author, views, likes, danmaku count, duration and link. | $0.0006 | $0.0012 | yes |
| `bilibili/replies` | **Replies under a comment (full thread)**. Send comment links; get every reply under each comment with text, likes, time and the replier's public profile. | $0.0004 | $0.0008 | yes |
| `bilibili/search` | **Search videos by keyword**. Send a keyword; get matching videos with title, author, views, likes, favorites, comments, danmaku count, duration, category and tags. | $0.0003 | $0.004 | yes |
| `bilibili/subtitles` | **Video subtitles (transcript, timed sentences)**. Send video links or BV IDs; get one record per video with the full transcript, timed sentences, language and whether it is machine-made. | $0.005 per subtitle record | $0.003 | no |
| `bilibili/video` | **Video details**. Send video links or BV IDs; get each video's title, author, views, likes, coins, favorites, shares, comments, danmaku count, tags and link. | $0.0025 | $0.0015 | no |

## Xiaohongshu (RedNote)

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `xiaohongshu/comments` | **Note comments**. Send note links or IDs; get each note's comments with text, likes, reply count, time and the commenter's public profile. | $0.0015 per item | $0.008 | yes |
| `xiaohongshu/explore` | **Discover page by channel**. Pick a discover-page channel; get the notes shown there with title, text, author, engagement counts and cover. | $0.0012 per item | $0.015 | yes |
| `xiaohongshu/groupSearch` | **Search group chats by keyword**. Send a keyword; get matching group chats with name, description, member count, member limit and last activity time. | $0.0012 per item | $0.015 | yes |
| `xiaohongshu/hotNotes` | **Hot notes board for a keyword**. Send a keyword and optional time window; get the creator platform's hot notes board with view counts and the author's followers. | $0.005 per item | $0.03 | yes |
| `xiaohongshu/imageSearch` | **Search images by keyword**. Send a keyword; get notes found by image search with cover image, text, author and engagement counts. | $0.002 per item | $0.015 | yes |
| `xiaohongshu/note` | **Note details**. Send note links or IDs; get each full note with text, images or video link, hashtags, author, engagement counts and IP location. | $0.012 per detail record | $0.008 | no |
| `xiaohongshu/productDetail` | **Product details**. Send product links or IDs; get one record per product with title, price, images, style count, rating and review count. | $0.04 per profile record | $0.012 | no |
| `xiaohongshu/products` | **Search products by keyword**. Send a keyword; get shop products with title, price in yuan, original price, sales count, shop name and ID, image and link. | $0.0025 per item | $0.008 | yes |
| `xiaohongshu/replies` | **Comments with all replies**. Send note links or IDs; get comments together with their replies, including the full thread for long ones, with author and likes. | $0.0015 per item | $0.008 | no |
| `xiaohongshu/reviews` | **Product reviews**. Send product links or IDs; get buyer reviews with text, star ratings, likes, photos, bought option, date and the reviewer's profile. | $0.0025 per item<br>$0.0025 per profile record | $0.008 | yes |
| `xiaohongshu/search` | **Search notes by keyword**. Send a keyword; get matching notes with title, description, author, likes, collects, comments, shares, cover and link. | $0.0012 | $0.015 | yes |
| `xiaohongshu/similarProducts` | **Products similar to a product**. Send product links or IDs; get the platform's similar-product suggestions with title, price, sales text, shop ID, image and link. | $0.002 per item | $0.015 | yes |
| `xiaohongshu/suggest` | **Search suggestions for a keyword**. Send a keyword; get the search suggestions the platform offers for it, each with its suggestion type. | $0.0025 per item | $0.015 | no |
| `xiaohongshu/topic` | **Notes under a topic**. Send topic page links or IDs; get the notes posted under each topic with title, author, engagement counts and link. | $0.0025 per item<br>$0.0025 per profile record | $0.008 | yes |
| `xiaohongshu/trends` | **Creator-centre trends**. Choose hot or inspiration topics; get creator-centre topics with title, type and a heat figure. | $0.0015 per item | $0.02 | yes |
| `xiaohongshu/user` | **Creator profile + recent notes**. Send profile links or IDs; get each creator's profile with followers, notes and likes received, plus recent notes. | $0.0012 per profile record<br>$0.0012 per item | $0.015 | yes |
| `xiaohongshu/userSearch` | **Search creators by keyword**. Send a keyword; get matching creators with nickname, user ID, RED ID, avatar, verified flag and followers. | $0.0012 per item | $0.008 | yes |

## X (Twitter)

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `twitter/communities` | **Communities by link or ID**. Send community links or IDs; get one record per community with name, description, member count, topic, banner and rules. | $0.0025 per detail record | $0.0015 | no |
| `twitter/communityMembers` | **Members of communities**. Send community links or IDs; get a page of members of each community, with handle, name, avatar and verification. | $0.00012 | $0.0015 | no |
| `twitter/communitySearch` | **Search communities by keyword**. Send keywords; get the communities matching each one, with name, member count, topic and banner. | $0.00025 | $0.0015 | yes |
| `twitter/communityTweets` | **Tweets of communities**. Send community links or IDs; get the tweets posted in each community, with text, counters, time, media and author data. | $0.00012 | $0.0015 | yes |
| `twitter/followers` | **Followers, following or affiliates**. Send handles or profile links; get the accounts following each profile, the accounts it follows, or its affiliates, with name, bio and counts. | $0.00012 | $0.0015 | yes |
| `twitter/listFollowers` | **Followers of lists**. Send list links or IDs; get the accounts following each list, with name, bio, counts and verification. | $0.00012 | $0.0015 | yes |
| `twitter/listMembers` | **Members of lists**. Send list links or IDs; get the accounts on each list, with name, bio, counts and verification. | $0.00012 | $0.0015 | yes |
| `twitter/listTweets` | **Tweets of lists**. Send list links or IDs; get the tweets of the accounts on each list, newest first, with text, counters, time, media and author data. | $0.00012 | $0.0015 | yes |
| `twitter/profiles` | **Profiles by handle or user ID**. Send handles or profile links; get one profile per account with bio, location, website, follower and tweet counts, verification, avatar and banner. | $0.0025 per profile record | $0.0015 | no |
| `twitter/replies` | **Replies to tweets**. Send tweet links or IDs; get the replies to each tweet, newest first, with text, counters, time and the replier's profile. | $0.00012 | $0.0015 | yes |
| `twitter/retweeters` | **Retweeters of tweets**. Send tweet links or IDs; get the accounts that retweeted each tweet, with name, bio and follower counts. | $0.00015 | $0.0015 | yes |
| `twitter/trends` | **Trending topics by country**. Send a country; get its trending topics on X, ranked, with X's label for each. | $0.00005 | $0.0015 | no |
| `twitter/tweets` | **Tweets by link or ID**. Send tweet links or IDs; get one record per tweet with text, counters, time, media and the author's public profile. | $0.0025 per detail record | $0.0015 | no |
| `twitter/userMedia` | **Media tweets of profiles**. Send handles or profile links; get each profile's tweets with photos or videos, newest first, with the media links. | $0.0005 | $0.003 | yes |
| `twitter/userReplies` | **Tweets and replies of profiles**. Send handles or profile links; get each profile's tweets and replies from newest to oldest, with text, counters, time and media. | $0.00012 | $0.0015 | yes |
| `twitter/userTweets` | **Tweets of profiles**. Send handles or profile links; get each profile's tweets from newest to oldest, with text, counters, time, media and author data. | $0.0002 | $0.0015 | yes |

## Xingtu (Douyin)

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `xingtu/anchorSearch` | **Find streamers**. Send a keyword; get live-stream hosts found on Xingtu with nickname, followers and categories. | $0.00015 | $0.002 | yes |
| `xingtu/contentTrendGuide` | **Content trend guide**. No input needed; get Xingtu's content trend guide: marketing trend reports and hot topics per industry. | $0.00006 | $0.0015 | yes |
| `xingtu/creator` | **Creator profiles**. Send Douyin account names; get each creator's full Xingtu profile with followers, performance, expected CPM and CPE, agency and audience breakdown. | $0.04 per detail record | $0.025 | no |
| `xingtu/creatorAnalytics` | **Creator analytics (audience, commerce, trends)**. Send Xingtu creator IDs or links; get each creator's audience breakdown, location, content and comment keywords, CPM and CPE, and daily followers. | $0.05 per analytics record | $0.03 | no |
| `xingtu/creatorCommerce` | **Creator seeding and order experience**. Send Xingtu creator IDs or links; get each creator's search lift after sponsored videos and the industries it took orders from. | $0.1 per commerce record | $0.06 | no |
| `xingtu/creatorVideos` | **Creator videos**. Send Xingtu creator IDs or links; get each creator's videos with plays, likes, comments and rates. | $0.0004 per video record | $0.003 | yes |
| `xingtu/ipActivityDetail` | **IP activity details**. Send IP activity IDs; get each activity's full record with highlights, plan link and incentive tiers. | $0.0025 | $0.0015 | no |
| `xingtu/ipCalendar` | **IP marketing calendar**. No input needed; get the IP activities running in Xingtu's IP marketing calendar, each with an activityId. | $0.00012 | $0.003 | yes |
| `xingtu/marketingCases` | **Marketing cases**. No input needed; get the marketing cases Xingtu publishes, one record per case. | $0.0001 | $0.0015 | yes |
| `xingtu/mcnSearch` | **Find MCN agencies**. Send an optional agency name; get MCN agencies with creator count, followers and scores. | $0.0008 | $0.01 | yes |
| `xingtu/ranking` | **Ranking lists**. Pick an official ranking list, period and category; get ranked creators with rank, previous rank and the list's own figures. | $0.0005 | $0.004 | yes |
| `xingtu/rateCard` | **Creator rate cards**. Send Xingtu creator IDs or links; get each creator's price card with every video type, settlement and price tier. | $0.06 per analytics record | $0.04 | no |
| `xingtu/search` | **Find creators**. Send a keyword and filters; get creators with followers, quotes, expected plays, CPM and CPE, indexes and recent videos. | $0.0005 | $0.003 | yes |
| `xingtu/similarCreators` | **Similar creators**. Send Xingtu creator IDs or links; get the creators Xingtu suggests as similar to each one. | $0.0002 | $0.0015 | yes |
| `xingtu/toutiaoSearch` | **Find Toutiao creators**. Send a keyword; get Toutiao creators found on Xingtu with nickname, followers and categories. | $0.00012 | $0.0015 | yes |
| `xingtu/videoReport` | **Video report**. Send Douyin video IDs or links; get one report per video with plays, engagement, daily trend, retention curve and top comments. | $0.03 per detail record | $0.02 | no |

## YouTube

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `youtube/channelInfo` | **Channel profile**. Send channel links, @handles or channel IDs; get each channel's name, handle, bio, subscribers, video count, total views, country and links. | $0.005 | $0.003 | no |
| `youtube/channelSearch` | **Search channels by keyword**. Send a keyword; get the channel that best matches it with name, handle, link, avatar, bio and subscribers. | $0.0015 | $0.0008 | yes |
| `youtube/channelShorts` | **Channel Shorts**. Send channel links, @handles or channel IDs; get each channel's Shorts with link, title, view count, thumbnail and channel ID. | $0.0004 | $0.004 | yes |
| `youtube/channelVideos` | **Channel videos**. Send channel links, @handles or channel IDs; get each channel's latest videos with title, views, length and upload time. | $0.0002 | $0.0015 | yes |
| `youtube/comments` | **Video comments**. Send video links or IDs; get each video's comments, top first: text, likes, reply count, age and the commenter's channel. | $0.00012 per comment record | $0.0015 | yes |
| `youtube/communityPosts` | **Channel community posts**. Send community post links or IDs; get each post's text, age, likes, comment count, images or poll options. | $0.0025 | $0.0015 | yes |
| `youtube/keywordSuggest` | **Search suggestions by keyword**. Send a search keyword; get the search phrases YouTube's search box suggests for it, in its order. | $0.00015 per suggestion record | $0.0015 | no |
| `youtube/postComments` | **Community post comments**. Send community post links or IDs; get each post's comments: text, likes, reply count, age and the commenter's channel. | $0.00012 per comment record | $0.0015 | yes |
| `youtube/relatedVideos` | **Related videos**. Send video links or IDs; get the videos YouTube suggests next to each video with title, channel, views and age. | $0.0004 | $0.0008 | yes |
| `youtube/search` | **Search videos by keyword**. Send a keyword; get matching videos with title, channel, views, length, upload time and snippet. | $0.0004 | $0.0025 | yes |
| `youtube/searchInChannel` | **Search inside channels**. Send channel links or handles and a keyword; get each channel's matching videos with title, views, length, upload time and snippet. | $0.0008 | $0.0015 | yes |
| `youtube/shorts` | **Search Shorts by keyword**. Send a keyword; get matching Shorts with link, title, view count and thumbnail. | $0.0002 | $0.0012 | yes |
| `youtube/videoDetail` | **Video details**. Send video links or IDs; get one record per video with title, description, views, likes, comment count, exact upload time, length, category and tags. | $0.0025 | $0.0015 | no |

## Pugongying (Xiaohongshu)

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `pugongying/blogger` | **Blogger profiles**. Send blogger user IDs or profile links; get one profile per blogger with followers, likes and saves, price quotes and median reads and engagements. | $0.15 per detail record | $0.1 | no |
| `pugongying/bloggerNotes` | **Notes of a blogger**. Send blogger user IDs or profile links; get each blogger's notes with title, date, reads, likes, saves and whether a note is sponsored or video. | $0.01 | $0.03 | yes |
| `pugongying/bloggerReport` | **Blogger reports**. Send blogger user IDs or profile links and report types; get one record per blogger and report, such as note performance, daily data or follower profile. | $0.05 per detail record | $0.015 | no |
| `pugongying/contentSquare` | **Content square**. Pick a board of the marketplace's content square; get its notes with title, date, reads, likes, saves, comments and the author's followers. | $0.005 | $0.03 | yes |
| `pugongying/keyword` | **Keyword statistics**. Send keywords; get one report per keyword with search index, note and blogger counts, impressions, reads, engagements and the blogger mix. | $0.05 per detail record | $0.03 | no |
| `pugongying/liveSearch` | **Live-commerce streamers**. Optionally send a streamer name; get live-commerce streamers with followers, live figures, viewer counts and sales ranges. | $0.005 | $0.03 | yes |
| `pugongying/noteReport` | **Note reports**. Send note IDs or note links; get one record per note with title, date, impressions, reads, likes, saves, comments and shares. | $0.05 per detail record | $0.015 | no |
| `pugongying/search` | **Find bloggers**. Send a keyword or filters; get bloggers with follower count, price quotes, median reads and engagements, categories and recent notes. | $0.004 | $0.04 | yes |
| `pugongying/similarBloggers` | **Similar bloggers**. Send blogger user IDs or profile links; get up to 8 bloggers listed as similar to each one, with the same fields as a search result. | $0.012 | $0.03 | yes |

## Huahuo

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `huahuo/creator` | **UP host profiles**. Send UP host nicknames; get each UP host's profile with quotes, engagement averages, top videos and follower and viewer breakdowns. | $0.025 per detail record | $0.02 | no |
| `huahuo/creatorTrends` | **UP host trend reports**. Send Bilibili UIDs or space links; get each UP host's trend report: follower growth, recent video plays, content mix and hit rate. | $0.025 per detail record | $0.02 | no |
| `huahuo/liveCreator` | **Live-streaming profiles**. Send Bilibili UIDs or space links; get each UP host's live profile: room, live level, guard count, peak online, live areas and marketplace scores. | $0.025 per detail record | $0.02 | no |
| `huahuo/liveSearch` | **Find live streamers**. Filter by content category and minimum followers; get live streamers with followers, growth, median plays, interaction rate and quotes. | $0.0012 | $0.015 | yes |
| `huahuo/rankings` | **Ranking boards**. Pick a ranking board; get its rows: top videos, products, or UP hosts by product, industry, category or X-Huo seeding board. | $0.0015 | $0.025 | yes |
| `huahuo/representativeVideos` | **Representative videos**. Send Bilibili UIDs or space links; get each UP host's representative videos with plays, likes, comments, danmaku and interaction rate. | $0.002 | $0.008 | no |
| `huahuo/search` | **Find UP hosts**. Search UP hosts by keyword, category and sort; get each with quotes, plays, CPM, follower growth and activity counts. | $0.0025 | $0.015 | yes |
| `huahuo/similarCreators` | **Similar UP hosts**. Send Bilibili UIDs or space links; get UP hosts similar in content with followers, total likes, video count, tags and quotes. | $0.0012 | $0.008 | no |

## JD.com

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `jd-product/product` | **Product details**. Send JD.com item links or IDs; get one full record per item with title, brand, model, color, stock quantity, shop name and return policy. | $0.06 per detail record | $0.04 | no |
| `jd-reviews/reviews/jobs` | **Product reviews**. Send JD item links or IDs; get buyer reviews with text, score, time, variant bought, images, follow-up review and the item's good and poor rates. Runs as a job only (POST /v1/{tool}/{mode} answers 409 use_jobs). | $0.01 per review record | $0.04 | no |
| `jd-search/search` | **Search products by keyword**. Send keywords; get matching products with title, price, lowest-price flag, shop, self-operated flag, review count text, image and category IDs. | $0.0015 | $0.03 | yes |
| `jd/descriptionImages` | **Description images and specs of items**. Send item IDs or links; get one record per item with the images of its long description page and its spec list. | $0.08 per detail record | $0.04 | no |
| `jd/product` | **Full product record of items**. Send item IDs or links; get one full record per item with brand, model, images, shop, delivery promise and services. | $0.08 per detail record | $0.04 | no |
| `jd/reviews/jobs` | **Buyer reviews of items**. Send item IDs or links; get buyer reviews of each item, newest first, with text, score, time, purchased variant and photos. Runs as a job only (POST /v1/{tool}/{mode} answers 409 use_jobs). | $0.01 per review record | $0.04 | no |
| `jd/search` | **Product search by keyword**. Send keywords; get matching products in JD's own order with price, shop, self-operated flag, review count text, image and category IDs. | $0.005 | $0.03 | yes |
| `jd/shop` | **Products of shops**. Send shop IDs or links; get each shop's products with item ID, link, title, shop name and the shop's total item count. | $0.015 | $0.04 | yes |

## Kuaishou

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `kuaishou/comments/jobs` | **Comments of videos**. Send video IDs or links; get each video's top-level comments with text, likes, reply count, time, commenter and the IP region shown next to the comment. Runs as a job only (POST /v1/{tool}/{mode} answers 409 use_jobs). | $0.00012 | $0.0015 | no |
| `kuaishou/featuredFeed` | **Featured videos feed (no input needed)**. No input needed; get the platform's featured videos with description, hashtags, play, like and comment counts and author. | $0.001 | $0.002 | yes |
| `kuaishou/hotLists` | **Hot and ranking lists**. Pick ranking lists; get hot list items with rank, title, subtitle, heat value, view count and item or user ID. | $0.00025 | $0.002 | yes |
| `kuaishou/live` | **Live status of users**. Send user IDs; get one record per user saying whether they are live now, with room caption, start time, cover and the user's card when live. | $0.003 | $0.002 | no |
| `kuaishou/search` | **Search by keyword**. Send keywords and a search type; get matching videos, photo posts, live rooms, sounds or hashtags. | $0.004 | $0.02 | yes |
| `kuaishou/searchUsers` | **Search users by keyword**. Send keywords; get matching users with ID, name, Kuaishou ID, bio, follower count, video count and verification. | $0.0012 | $0.015 | yes |
| `kuaishou/userVideos/jobs` | **Videos of a user**. Send numeric user IDs; get each user's latest or most popular videos with description, play, like and comment counts and publish time. Runs as a job only (POST /v1/{tool}/{mode} answers 409 use_jobs). | $0.001 | $0.008 | no |
| `kuaishou/videoDetails` | **Video details**. Send video IDs or links; get one record per video with description, hashtags, play, like, comment, share and collect counts and author. | $0.0025 | $0.0015 | no |

## Reddit

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `reddit/comments` | **Comments of posts**. Send post links or IDs; get each post's comments with text, score, author, depth, parent comment and time. | $0.0006 | $0.003 | yes |
| `reddit/feed` | **Feed (popular, home, news, games)**. Pick a feed (popular, home, news or games); get its current posts with title, score, comment count, subreddit and author. | $0.0005 | $0.0015 | yes |
| `reddit/search` | **Search posts by keyword**. Send a keyword; get matching posts across Reddit with title, text, score, comment count, subreddit, author and time. | $0.0005 | $0.0015 | yes |
| `reddit/subreddit` | **Subreddit posts**. Send subreddit names or links; get each subreddit's hot, newest, top or most-commented posts, optionally filtered by keyword. | $0.0004 | $0.0015 | yes |
| `reddit/subredditInfo` | **Subreddit info**. Send subreddit names or links; get one record per subreddit with description, members, weekly activity and creation date. | $0.0025 | $0.0015 | no |
| `reddit/userComments` | **Comments of users**. Send usernames or profile links; get the comments each user has written, with the title of the post they were written under. | $0.0005 | $0.0015 | yes |
| `reddit/userPosts` | **Posts of users**. Send usernames or profile links; get the posts each user has written with title, text, score, subreddit and time. | $0.00025 | $0.0015 | yes |
| `reddit/userProfile` | **User profiles**. Send usernames or profile links; get one record per user with bio, karma, post and comment counts and account age. | $0.0025 | $0.0015 | no |

## TikTok Creative Center

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `tiktok-creative-center/adDetail` | **Ad details and analyses**. Send ad IDs or Creative Center ad links; get each ad's details with objectives, countries, likes, comments, shares and landing page, plus an optional retention curve. | $0.0025 | $0.0015 | yes |
| `tiktok-creative-center/musicChart` | **Music charts**. Pick a chart; get its tracks with rank, title, artist, album, duration, video count, language and theme tags. | $0.00005 | $0.0015 | yes |
| `tiktok-creative-center/searchInsights` | **Creator search insights**. No input needed; get topics people search for, each with popularity, video count, weekly trend, categories and the reason it is trending. | $0.00025 | $0.0015 | yes |
| `tiktok-creative-center/spotlightAds` | **Spotlight ads**. No input needed; get the spotlight ads the platform picks, with brand, industry, objective and the highlight text explaining why each works. | $0.0005 | $0.0015 | no |
| `tiktok-creative-center/topAds` | **Top ads**. Send keywords, or none; get top-performing ads with title, brand, industry, objective, likes, CTR, cost level and video link. | $0.00025 | $0.002 | yes |
| `tiktok-creative-center/trendingHashtags` | **Trending hashtags**. Pick a region and a period; get trending hashtags with rank, views, post count, industries, popularity curve and top creators. | $0.00015 per trend record | $0.0015 | yes |
| `tiktok-creative-center/trendingSearches` | **Trending search words**. No input needed; get about 96 trending search words, ranked, with the time each was captured. | $0.00025 | $0.0015 | yes |
| `tiktok-creative-center/trendingVideos` | **Trending videos**. Pick a region; get top trending videos with rank, title, author, views, engagement rate and six-second view rate. | $0.0001 per trend record | $0.002 | yes |

## Lemon8

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `lemon8/comments` | **Post comments**. Send post links or IDs; get the comments under each Lemon8 post, with text, likes, reply count, time and commenter. | $0.00025 | $0.003 | yes |
| `lemon8/followers` | **Followers / following**. Send numeric user IDs; get the accounts following each Lemon8 account, or the accounts it follows, with handle, name and bio. | $0.00012 per user record | $0.0015 | yes |
| `lemon8/postDetails` | **Post details**. Send post links or IDs; get each Lemon8 post in full: text, images, likes, saves, comments, views and author with follower count. | $0.0025 per detail record | $0.0015 | no |
| `lemon8/profiles` | **Account profiles**. Send numeric user IDs; get each Lemon8 account's handle, name, bio, followers, following, posts and likes received. | $0.0025 per detail record | $0.0015 | no |
| `lemon8/search` | **Search posts by keyword**. Send keywords; get the Lemon8 posts each one finds, with title, text, images, likes, saves, comments and author. | $0.0004 per search result record | $0.0015 | yes |
| `lemon8/topicPosts` | **Topic posts**. Send topic links or IDs; get the current posts of each Lemon8 topic, with title, text, images, likes and author. | $0.0005 per topic post record | $0.003 | no |
| `lemon8/trending` | **Trending search words**. No input needed; get the trending search words on Lemon8, ranked. | $0.00025 | $0.0015 | no |

## Threads

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `threads/postDetails` | **Post details**. Send Threads post links; get each post itself with text, like, reply, repost and quote counts, pictures, video and author. | $0.0012 | $0.0008 | no |
| `threads/replies` | **Replies of posts**. Send Threads post links; get each post's direct replies with text, likes, reply count, time and the replier's username. | $0.0006 | $0.004 | yes |
| `threads/search` | **Search posts by keyword**. Send search keywords; get matching posts with text, likes, replies, reposts, time and author, up to 20 posts per keyword. | $0.0005 | $0.003 | yes |
| `threads/searchProfiles` | **Search profiles by keyword**. Send search keywords; get matching profiles with username, name, ID, picture and verified flag, up to 10 per keyword. | $0.0006 | $0.003 | no |
| `threads/userPosts` | **Profile posts**. Send usernames or profile links; get each profile's latest posts with text, counts, media, and the author's bio and follower count. | $0.0002 | $0.0015 | yes |
| `threads/userReplies` | **Profile replies**. Send usernames or profile links; get the recent replies each profile wrote, each with the post it answers. | $0.0004 | $0.0015 | yes |
| `threads/userReposts` | **Profile reposts**. Send usernames or profile links; get the original posts each profile reposted, with who reposted them and when. | $0.0025 | $0.0015 | no |

## TikTok Shop

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `tiktok-shop/category` | **Products of a category**. Pick a category and market; get a random batch of its products with price, units sold, rating, review count and shop. | $0.00025 | $0.0015 | yes |
| `tiktok-shop/hotSelling` | **Hot-selling products**. Pick a market; get its hot-selling products with price, units sold, rating, review count and shop. | $0.0003 | $0.002 | yes |
| `tiktok-shop/keywordSuggest` | **Keyword suggestions**. Send keywords and a market; get the search-box suggestions TikTok Shop shows for each keyword, in its order. | $0.00008 per suggestion record | $0.0015 | no |
| `tiktok-shop/product` | **Product details (SKUs, stock)**. Send product IDs or links; get full details with description, brand, category, every SKU with price and stock, shipping and shop stats. | $0.0025 per detail record | $0.002 | no |
| `tiktok-shop/reviews` | **Product reviews**. Send product IDs or links; get each product's reviews with text, star rating, date, purchased variant and the reviewer's public profile. | $0.00025 | $0.0015 | yes |
| `tiktok-shop/search` | **Search products by keyword**. Send a keyword and a market; get matching products with price, discount, units sold, rating, review count, shop and image. | $0.0003 | $0.002 | no |
| `tiktok-shop/shop` | **Shop products**. Send store links or seller IDs; get every product the shop sells with price, units sold, rating and review count. | $0.00025 | $0.0015 | yes |

## Taobao

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `taobao/product` | **Product details**. Send Taobao or Tmall item IDs or links; get one full record per item with title, catalogue price (can differ from the price shown on the page), SKUs with stock, images, video, shop, attributes and ship-from location. | $0.05 per product detail record | $0.03 | no |
| `taobao/questions` | **Questions and answers of items (问大家)**. Send item IDs or links; get each item's buyer questions with answer count, time and the first answer Taobao shows. | $0.005 | $0.03 | yes |
| `taobao/reviews` | **Buyer reviews of items**. Send item IDs or links; get buyer reviews of each item with text, rating, time and the buyer's public fields. | $0.006 per review record | $0.04 | yes |
| `taobao/search` | **Search products by keyword**. Send keywords; get matching products with title, price, discount price, sales text, shop name and ratings, item location and image. | $0.006 | $0.04 | yes |
| `taobao/shop` | **Products of shops**. Send seller IDs or shop links; get each shop's products, newest first, with item ID, title, price, sales text and image. | $0.012 | $0.08 | yes |
| `taobao/shopProducts` | **Products of shops by seller ID and shop ID (60 per request)**. Send seller ID and shop ID pairs; get each shop's best-selling products, 60 per request, with price, sales text and image. | $0.006 | $0.04 | yes |

## 1688

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `1688/crossBorder` | **Search offers with English titles (cross-border)**. Send keywords; get cross-border offers with English titles, price, wholesale price tiers, recent orders and supplier name. | $0.0015 | $0.02 | yes |
| `1688/factorySearch` | **Search factories by keyword**. Send keywords; get factories with location, main products, years on 1688, scores and verification flags. | $0.0015 | $0.02 | yes |
| `1688/imageSearch` | **Find offers by product image**. Send product image links; get similar offers with price, wholesale price tiers, recent orders and supplier name. | $0.0015 | $0.02 | yes |
| `1688/reviews` | **Buyer reviews of offers**. Send offer IDs or links; get buyer reviews with rating, text, images, the variant bought and the date. | $0.003 per review record | $0.02 | yes |
| `1688/search` | **Search products by keyword**. Send keywords; get matching offers with price, wholesale price tiers, recent orders, supplier name, scores, verification flags and location. | $0.001 | $0.02 | yes |

## Douban

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `douban/comments/jobs` | **Short comments of subjects**. Send film or series links or IDs; get short comments with text, rating, likes, commenter name and location. Runs as a job only (POST /v1/{tool}/{mode} answers 409 use_jobs). | $0.003 | $0.02 | no |
| `douban/hot` | **Recent hot movies or TV**. Pick movies or TV series; get Douban's recent hot list with rank, title, score, rating count and summary. | $0.003 | $0.02 | yes |
| `douban/review` | **Review full text**. Send review links or IDs; get each review's full text with title, rating, reviewer, time, forwards and saves. | $0.03 per detail record | $0.02 | no |
| `douban/reviews` | **Review list of subjects**. Send film or series links or IDs; get the review list, newest first, with title, rating, excerpt, upvotes and reply count. | $0.003 | $0.02 | yes |
| `douban/subject` | **Subject details**. Send film or series links or IDs; get title, year, score, genres, directors, cast, regions, languages, release dates and IMDb ID. | $0.03 per subject record | $0.02 | no |

## Amazon

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `amazon/bestSellers` | **Best Sellers ranking**. Send Best Sellers category paths and a marketplace; get ranked products with rank, title, price, rating, rating count and rank change. | $0.0015 | $0.02 | yes |
| `amazon/category` | **Products of a category**. Send category IDs and a marketplace; get the category's products with ASIN, title, price, rating, rating count and badges. | $0.003 | $0.02 | yes |
| `amazon/reviews` | **Featured reviews of products**. Send product ASINs or links and a marketplace; get the featured reviews of each product with rating, title, text, date, verified-purchase flag, helpful votes, reviewer and the product's rating split. | $0.003 | $0.02 | no |
| `amazon/search` | **Search products by keyword**. Send keywords or ASINs and a marketplace; get matching products with ASIN, title, price, rating, rating count, monthly sales text and badges. | $0.003 | $0.025 | yes |

## Douyin Shop

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `douyin-shop/product` | **Details of products**. Send product IDs or links; get one record per product with title, images, total sales, positive rate, services and shop. | $0.05 per detail record | $0.03 | no |
| `douyin-shop/reviews` | **Reviews of products**. Send product IDs or links; get buyer reviews with rating, text, time, variant bought, likes, images, shop reply and masked reviewer name. | $0.005 per review record | $0.03 | yes |
| `douyin-shop/search` | **Search products by keyword**. Send Chinese keywords; get matching products with price, monthly sales, 30-day daily sales, positive rate, shop score and commission rate. | $0.004 | $0.04 | yes |
| `douyin-shop/shop` | **Products of shops**. Send shop IDs or links; get each shop's products with price, monthly sales, shop ID and tags. | $0.006 | $0.04 | yes |

## TikTok LIVE

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `tiktok-live/liveGifters` | **Top gifters of a live room**. Send TikTok handles or live links; get the top gifters of a live room (up to 30) with rank, user ID, handle, nickname and coins sent. | $0.0025 per rank lite record | $0.003 | yes |
| `tiktok-live/liveRanking` | **Daily creator ranking**. Pick a day; get the daily ranking of top live creators (up to 99 rows) with rank, creator, followers and score. | $0.00025 per rank record | $0.0015 | yes |
| `tiktok-live/liveSearch` | **Live search**. Send keywords; get live rooms with title, current and total viewers, likes, start time, host handle, nickname and followers, and link. | $0.00025 | $0.002 | yes |
| `tiktok-live/liveStatus` | **Live status**. Send TikTok handles or live links; get one record per user saying live or offline, with room title, viewers, start time and host stats when live. | $0.003 | $0.002 | no |

## Telegram

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `telegram/channelInfo` | **Channel info**. Send public channel usernames or links; get one record per channel with name, verified flag, description, subscribers, photo, video and link counts. | $0.002 per profile record | $0.001 | yes |
| `telegram/channelPosts` | **Channel messages**. Send public channel usernames or links; get each channel's latest messages with text, time, views, reactions, link and media links. | $0.00025 | $0.0015 | yes |
| `telegram/search` | **Search channel messages by keyword**. Send channels and keywords; get the messages containing each keyword among a channel's most recent posts, with text, time, views and reactions. | $0.0003 | $0.0015 | yes |

## Toutiao

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `toutiao/article` | **Articles (full text, counts, author)**. Send article IDs or links; get each article's full text, images, read, like, comment and share counts, publish time and author. | $0.003 | $0.002 | no |
| `toutiao/comments` | **Comments of articles or videos**. Send article or video IDs or links; get comments with text, time, likes, reply count, IP location and the commenter's public profile. | $0.0002 | $0.0012 | yes |
| `toutiao/video` | **Videos (details, counts, stream link)**. Send video IDs or links; get each video's title, duration, size, cover, stream link, play, like and comment counts, and author. | $0.0025 | $0.0015 | no |

## Youku

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `youku/profile` | **Profiles of uploaders**. Send uploader IDs or channel links; get one public profile per uploader with name, bio, verification, followers, following, likes and IP location. | $0.03 per detail record | $0.02 | no |
| `youku/search` | **Search videos by keyword**. Send keywords; get matching Youku videos with title, link, duration, danmaku count, uploader and the series they belong to. | $0.008 | $0.02 | yes |
| `youku/video` | **Details of videos**. Send video IDs or links; get one record per video with exact publish time, category, likes, comments, series info and the uploader's public card. | $0.03 per detail record | $0.02 | no |

## IMDb

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `imdb/chart` | **Top 250 chart**. Choose the Top 250 movies or TV shows; get each entry in chart order with rank, title, year, rating, vote count and IMDb ID. | $0.0015 | $0.01 | yes |
| `imdb/news` | **News by category**. Choose an IMDb news section; get the latest news items with headline, text excerpt, publish time, author, source and image. | $0.0015 | $0.01 | yes |

## WeChat Index

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `wechat-index/suggestions` | **Search suggestions (autocomplete words)**. Send keywords; get one record per keyword with the autocomplete words WeChat shows in its search box, in WeChat's order. | $0.25 | $0.15 | no |
| `wechat-index/trend` | **Keyword trend (30-day WeChat Index)**. Send keywords; get one record per keyword with the 30-day WeChat Index daily series plus latest, average and peak values. | $0.25 | $0.15 | no |

## AliExpress

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `aliexpress/search` | **Search products by keyword**. Send keywords, a currency and a sort order; get matching products with price, units sold, rating, image and an ad flag. | $0.003 | $0.02 | yes |

## China web search

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `china-search/search` | **Search social media and news by keyword**. Send keywords and an optional time window; get public posts from news sites, Weibo, WeChat, Zhihu, Douyin, Xiaohongshu and more with title, text, author, link and time. | $0.008 | $0.04 | yes |

## Xianyu

| Endpoint id | What you get | Price | Min / page | Cursor paging |
|---|---|---|---|---|
| `xianyu/search` | **Search listings by keyword**. Send a keyword; get matching listings with price, price cut, want count, publish time, location, shipping, tags and photos. | $0.02 | $0.12 | no |

Prices are in USD. Topping up adds a payment fee, shown before you pay; prices per record do not include it.
