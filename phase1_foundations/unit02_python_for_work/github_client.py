"""
第一阶段 · 单元 2（P1-U2）实战：用 httpx + @dataclass + try/except 构建高可靠 GitHub API 客户端

运行方式（用你刚建好的 uv 虚拟环境）：
    uv run python phase1_foundations/unit02_python_for_work/github_client.py
"""

from dataclasses import dataclass
import httpx


# ==========================================
# 第 1 步：定义数据结构 @dataclass
# 目标：用 RepoInfo 固定住我们要提取的 4 个字段，告别散乱字典！
# 字段：
#   - full_name: str     (例如 "tiangolo/fastapi")
#   - stars: int         (对应接口返回的 stargazers_count)
#   - language: str      (对应接口返回的 language，可能为 None，注意兜底成 "Unknown")
#   - description: str   (对应接口返回的 description，可能为 None，注意兜底成 "无简介")
# ==========================================
@dataclass
class RepoInfo:
    full_name: str
    stars: int
    language: str
    description: str


# ==========================================
# 第 2 步：编写 fetch_repo(repo_name: str) -> RepoInfo
# 要求：
# 1. 拼出 URL: f"https://api.github.com/repos/{repo_name}"
# 2. 用 httpx.get(url, timeout=10.0) 发请求
# 3. 调用 resp.raise_for_status() 检查状态码（非 2xx 会自动抛 httpx.HTTPStatusError）
# 4. 用 data = resp.json() 解析 JSON
# 5. 返回一个 RepoInfo(...) 对象（注意：data.get("language") or "Unknown" 防止 None！）
# ==========================================
def fetch_repo(repo_name: str) -> RepoInfo:
    url = f"https://api.github.com/repos/{repo_name}"
    resp = httpx.get(url, timeout=10.0)
    resp.raise_for_status()
    data = resp.json()
    return RepoInfo(
        full_name=data["full_name"],
        stars=data["stargazers_count"],
        language=data.get("language") or "Unknown",
        description=data.get("description") or "无简介",
    )


# ==========================================
# 第 3 步：在 main() 里调用 fetch_repo，并用 try / except 优雅处理 3 种真实故障
# 测试这两个仓库：
#   1) 存在的仓库："tiangolo/fastapi"
#   2) 不存在的仓库："tiangolo/this-repo-does-not-exist-9999"
#
# 需要捕获的具体异常：
#   - httpx.HTTPStatusError as e:
#       如果 e.response.status_code == 404 -> 打印 "找不到该仓库"
#       如果 e.response.status_code == 403 or 429 -> 打印 "触发 GitHub API 限流"
#       其他状态码 -> 打印状态码
#   - httpx.TimeoutException:
#       打印 "请求超时，请检查网络"
#   - httpx.RequestError as e:
#       打印 "网络请求失败"（比如断网、代理连不上）
# ==========================================
def main():
    test_repos = [
        "tiangolo/fastapi",
        "tiangolo/this-repo-does-not-exist-9999",
    ]
    for repo_name in test_repos:
        print(f"\n正在查询: {repo_name} ...")
        # 在这里写 try / except 调用 fetch_repo(repo_name) 并打印结果
        try:
            repo_info = fetch_repo(repo_name)
            print(f"仓库全名: {repo_info.full_name}")
            print(f"星标数: {repo_info.stars}")
            print(f"主要语言: {repo_info.language}")
            print(f"简介: {repo_info.description}")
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

if __name__ == "__main__":
    main()
