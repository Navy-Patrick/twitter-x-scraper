"""
爬取 Twitter/X 指定博主的全部 Posts（不含评论、转推等无关内容）

使用说明：
1. 将 cookies.json 中的 auth_token 和 ct0 替换为你自己账号的真实 Cookie
2. 修改下方 TARGET_USERS 列表，填入目标博主的用户名（不含 @）
3. 运行: python crawl_user_posts.py
"""

from __future__ import annotations

from Scweet import Scweet, ScweetConfig
from Scweet.logging_config import configure_logging  # noqa: F401

# ── 配置区域（按需修改）─────────────────────────────────────────────

# 目标博主用户名列表（不含 @），可填多个
TARGET_USERS = [
    "Morris_LT",   # 示例，替换为你要爬的博主
]

# 爬取数量上限（None = 不限；建议先设小值测试）
LIMIT = None

# 历史爬取时间范围（按需修改，分段爬取可突破近期限制）
# 格式："YYYY-MM-DD"，设为 None 则默认爬取最近30天
SINCE = "2024-01-01"   # 从这个日期开始爬
UNTIL = "2026-03-30"   # 爬到这个日期为止

# Cookie 文件路径（默认读取项目根目录 cookies.json）
COOKIES_FILE = "cookies.json"

# 代理设置（按你本机实际情况填写；不使用代理设为 None）
# 例如："http://127.0.0.1:7890"
PROXY = None

# 结果保存目录
SAVE_DIR = "outputs"

# ─────────────────────────────────────────────────────────────────────


def main() -> None:
    # 开启日志，方便观察进度
    configure_logging(profile="simple", level="INFO", force=True)

    # 初始化客户端
    s = Scweet(
        cookies_file=COOKIES_FILE,
        config=ScweetConfig(
            concurrency=1,            # 单账号建议 concurrency=1，避免触发风控
            daily_requests_limit=50,  # 每日请求上限，保守设置
            daily_tweets_limit=1000,  # 每日推文采集上限
            min_delay_s=3.0,          # 请求间最小延迟（秒），越大越稳定
            manifest_scrape_on_init=False,  # 国内网络无法直连x.com，使用缓存manifest
            proxy=PROXY,              # 代理设置，国内访问x.com必须配置
            save_dir=SAVE_DIR,
        ),
    )

    for username in TARGET_USERS:
        print(f"\n{'='*50}")
        print(f"开始爬取 @{username} 的全部 Posts ({SINCE} ~ {UNTIL})...")
        print(f"{'='*50}")

        tweets = s.search(
            from_users=[username],  # 只爬该用户发的原创帖
            tweet_type="originals_only",  # 只要原创Posts，过滤掉转推和回复
            since=SINCE,
            until=UNTIL,
            limit=LIMIT,
            save=True,
            save_format="json",
            save_name=f"{username}_posts",
        )

        print(f"\n@{username} 爬取完成，共获得 {len(tweets)} 条 Posts")
        print(f"结果已保存至 {SAVE_DIR}/{username}_posts.json")

        # 打印前5条预览
        if tweets:
            print("\n--- 前5条预览 ---")
            for t in tweets[:5]:
                tweet_id = t.get("tweet_id", t.get("id", "N/A"))
                text = t.get("text", t.get("full_text", ""))
                created = t.get("timestamp", t.get("created_at", ""))
                print(f"  [{created}] {tweet_id}: {text[:80]}...")


if __name__ == "__main__":
    main()
