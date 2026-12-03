"""
第一阶段 · 单元 2（Day 03 实战）：生产级 GitHub 仓库查询 CLI 工具

运行示例：
    uv run python phase1_foundations/unit02_python_for_work/repo_cli.py tiangolo/fastapi encode/httpx
    uv run python phase1_foundations/unit02_python_for_work/repo_cli.py tiangolo/fastapi --format json --output report.json
    uv run python phase1_foundations/unit02_python_for_work/repo_cli.py tiangolo/fastapi encode/httpx --format md --output report.md
"""

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

import httpx

# 跨文件复用你昨天写好的 RepoInfo 和 fetch_repo（不复制粘贴！）
from github_client import RepoInfo, fetch_repo


# ==========================================
# 第 1 步：编写命令行参数解析器 build_parser()
# 支持：
#   - repos (位置参数, nargs="+")
#   - --format (choices=["table", "json", "md"], default="table")
#   - --output (default=None)
# ==========================================
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="查询 GitHub 仓库信息的 CLI 工具"
    )
    parser.add_argument(
        "repos",
        nargs="+",
        help="要查询的 GitHub 仓库名（例如 tiangolo/fastapi）",
    )
    parser.add_argument(
        "--format",
        choices=["table", "json", "md"],
        default="table",
        help="输出格式（默认 table）",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="输出文件路径（默认打印到控制台）",
    )
    return parser


# ==========================================
# 第 2 步：编写 3 个纯格式化函数（只返回字符串，方便 Day 04 写 pytest 测试！）
# ==========================================
#此函数的作用是将 RepoInfo 对象列表格式化为表格字符串
def format_table(results: list[RepoInfo]) -> str:
    header = f"{'仓库名':<30} {'⭐️':>8} {'语言':<15} {'简介'}\n"
    separator = "-" * 80 + "\n"
    rows = [
        f"{repo.full_name:<30} {repo.stars:>10} {repo.language:<15} {repo.description}"
        for repo in results
    ]
    return header + separator + "\n".join(rows)


def format_json(results: list[RepoInfo]) -> str:
    return json.dumps([asdict(repo) for repo in results], ensure_ascii=False, indent=4)


def format_markdown(results: list[RepoInfo]) -> str:
    header = "| 仓库名 | ⭐️ | 语言 | 简介 |\n"
    separator = "| --- | --- | --- | --- |\n"
    rows = [
        f"| {repo.full_name} | {repo.stars} | {repo.language} | {repo.description} |"
        for repo in results
    ]
    return header + separator + "\n".join(rows)

# ==========================================
# 第 3 步：在 main() 里串起全流程
# 1. 解析命令行参数 args =  
# 2. 遍历 args.repos 调用 fetch_repo(name)，用 try/except 隔离单条失败
# 3. 如果全部失败（not results），打印提示并 sys.exit(1)
# 4. 根据 args.format 选择对应格式化函数生成 report 字符串
# 5. 如果传了 args.output，用 Path(args.output).write_text(..., encoding="utf-8") 写文件；否则 print(report)
# ==========================================
def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    results = []
    for repo_name in args.repos:
        print(f"\n正在查询: {repo_name} ...")
        try:
            repo_info = fetch_repo(repo_name)
            results.append(repo_info)
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                print("找不到该仓库")
            elif e.response.status_code in (403, 429):
                print("触发 GitHub API 限流")
            else:
                print(f"HTTP 错误，状态码: {e.response.status_code}")
        except httpx.TimeoutException:
            print("请求超时，请检查网络")
        except httpx.RequestError as e:
            print(f"网络请求失败:{e}")
            # 3. 如果全部查询失败，提示并返回非 0 退出码
    if not results:
        print("所有仓库均查询失败，未生成报告。")
        sys.exit(1)

    # 4. 根据 args.format 选择格式化函数
    if args.format == "json":
        report = format_json(results)
    elif args.format == "md":
        report = format_markdown(results)
    else:
        report = format_table(results)

    # 5. 写入文件或打印到屏幕
    if args.output:
        Path(args.output).write_text(report, encoding="utf-8")
        print(f"\n报告已保存到: {args.output}")
    else:
        print("\n" + report)
if __name__ == "__main__":
    main()
