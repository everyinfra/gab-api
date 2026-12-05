"""Gab API 示例（Gab API in Python）。

  python main.py profile a --out profile.json           # 账号资料 / profile
  python main.py posts a --out posts.csv                # 账号帖子 / posts
  python main.py post "<帖子链接>" --out post.json      # 单条帖子 / post
  python main.py replies "<帖子链接>" --out replies.csv # 回复 / replies
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    pr = sub.add_parser("profile", help="账号资料 / an account")
    pr.add_argument("username")
    po = sub.add_parser("posts", help="账号的公开帖子 / an account's posts")
    po.add_argument("username")
    pos = sub.add_parser("post", help="单条帖子 / one post")
    pos.add_argument("url")
    r = sub.add_parser("replies", help="帖子的回复 / replies to a post")
    r.add_argument("url")
    for x in (pr, po, pos, r):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "profile":
        rows, charged = fetch("profile", {"username": a.username})
    elif a.cmd == "posts":
        rows, charged = fetch("user_posts", {"username": a.username})
    elif a.cmd == "post":
        rows, charged = fetch("post", {"url": a.url})
    else:
        rows, charged = fetch("replies", {"url": a.url})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
