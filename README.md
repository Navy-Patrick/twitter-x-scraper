# X / Twitter 抓取项目（本地版）

这是一个基于 `Scweet` 的本地抓取项目，主要用于抓取指定账号在时间范围内的原创帖子，并将结果保存为 **JSON**。

## 目录说明

- `crawl_user_posts.py`：面向本项目的主抓取脚本（推荐直接运行）
- `Scweet/`：抓取核心实现与 CLI
- `cookies.json`：本地账号 Cookie 配置文件（你需要自行填写）
- `outputs/`：抓取结果输出目录（默认 JSON）

## 运行环境

- Python 3.10+
- Windows / macOS / Linux

## 安装依赖

在项目根目录执行：

```bash
pip install -r requirements.txt
```

## 配置 Cookie（必做）

1. 登录 x.com
2. 打开浏览器开发者工具（F12）
3. 在 Cookies 中找到 `auth_token` 和 `ct0`
4. 写入项目根目录 `cookies.json`

`cookies.json` 示例：

```json
[
  {
    "username": "your_account",
    "cookies": {
      "auth_token": "YOUR_AUTH_TOKEN",
      "ct0": "YOUR_CT0"
    }
  }
]
```

## 快速开始

编辑 `crawl_user_posts.py` 中配置项：

- `TARGET_USERS`：目标用户名列表（不带 `@`）
- `SINCE` / `UNTIL`：抓取时间范围（`YYYY-MM-DD`）
- `LIMIT`：抓取上限（`None` 表示不限）
- `PROXY`：代理地址（如不需要则保持 `None`）

运行：

```bash
python crawl_user_posts.py
```

## 输出格式（统一 JSON）

当前项目已统一为 JSON 输出：

- Python 脚本默认 `save_format="json"`
- CLI 默认 `--save-format json`
- 默认输出目录：`outputs/`
- 默认文件名：`<用户名>_posts.json`

## CLI 用法示例

```bash
# 搜索并保存 JSON
scweet --auth-token TOKEN search "python" --since 2025-01-01 --limit 100 --save

# 抓取某用户主页推文并保存 JSON
scweet --auth-token TOKEN profile-tweets elonmusk --limit 100 --save

# 抓取 followers 并保存 JSON
scweet --auth-token TOKEN followers elonmusk --limit 200 --save

# 直接打印 JSON 到终端
scweet --cookies-file cookies.json user-info elonmusk --pretty
```

## 常见问题

1. 抓取为空或报认证错误
   - 检查 `cookies.json` 是否有效、是否过期
2. 网络报错或超时
   - 检查本地网络与 `PROXY` 配置是否正确
3. 触发限流
   - 降低并发、增大请求间隔，缩小时间窗口分段抓取

## 合规提醒

本项目通过网页接口抓取数据，不属于官方 API。请遵守目标平台条款与当地法律法规，仅用于合法合规用途。
