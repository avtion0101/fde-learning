# FDE（Forward Deployed Engineer）高密度转行学习计划（每日 3.5 小时充实版）

> **更新日期**：2026-12-01 ｜ **总周期**：16 周（4 个月，约 360 小时硬核实战）  
> **每日投入标准**：**3~4 小时/天**（每周 6 天主攻 + 周日复盘自测，每周 22~24 小时）  
> **完全兼容**：100% 保留原有 4-Phase 全部 32 个单元、4 次通关考试（Exit Test）、Flashcards 闪卡、4 个 Capstone 选题，并将 **Anthropic 最新 11 门 FDE 官方课** + **MCP / Claude Code / Evals / Palantir 拆解与排错** 全部打散到**每天的实战课表**里。

---

## 零、每日 3.5 小时「绝不注水」固定课表结构

为了杜绝“一天只写 10 行代码”的假学习，从 Day 02 起，**每天严格由 3 大硬核模块组成**：

| 模块 | 时长 | 做什么 | 验收标准（没做到不算过关） |
|---|---:|---|---|
| **模块 A：理论精讲 + 官方课** | 45–60 分钟 | 精讲讲义核心原理 + 对应 Anthropic 官方课核心拆解 | 当场口答 2–3 道真实 FDE 客户/工程场景题 |
| **模块 B：硬核动手编码 / 实验** | 120 分钟 | 每天落地一个**完整可运行的工程模块**（不拖泥带水） | 终端实跑通过 + 覆盖异常边界 + 代码 Review |
| **模块 C：刷题 + 手动 Git/PR + 复盘** | 30–45 分钟 | 刷 2–3 道 Python/SQL 题 + **本人手动切分支 Commit & 提 PR 合并** + 写入 Obsidian 复盘 | GitHub 留下真实 PR 记录 + 生成 `02-每日学习复盘/YYYY-MM-DD DayXX.md` |

> **原有 5 份学习包参考入口（保留全部原练习与闪卡）**：
> - [Forward Deployed Engineer (FDE) Learning Roadmap.md](file:///Volumes/CC/Forward%20Deployed%20Engineer%20(FDE)%20Learning%20Roadmap.md)
> - [FDE Phase 1 Study Pack Foundations.md](file:///Volumes/CC/FDE%20Phase%201%20Study%20Pack%20Foundations.md)
> - [FDE Phase 2 Study Pack Data and Integration.md](file:///Volumes/CC/FDE%20Phase%202%20Study%20Pack%20Data%20and%20Integration.md)
> - [FDE Phase 3 Study Pack Applied AI.md](file:///Volumes/CC/FDE%20Phase%203%20Study%20Pack%20Applied%20AI.md)
> - [FDE Phase 4 Study Pack Customer-Facing Skills.md](file:///Volumes/CC/FDE%20Phase%204%20Study%20Pack%20Customer-Facing%20Skills.md)

---

## 一、16 周四阶段全景总览

| 阶段 | 周次 | 核心技术栈与能力 | 融入的 Anthropic FDE 课 | 阶段硬核通关考（Exit Test） |
|---|---|---|---|---|
| **Phase 1：工程地基** | **W01–W04**<br/>(Day 01–28) | Python 工程化、异步、`pytest`、PostgreSQL、FastAPI、Git/Linux、Docker、云部署 | `#01` `#02` `#06` `#07` | 公网上线的 Postgres + FastAPI 服务（含完整测试与 README） |
| **Phase 2：数据与集成** | **W05–W08**<br/>(Day 29–56) | `pandas/polars` 百万行清洗、星型建模、DuckDB/dbt、Airflow/Dagster、OAuth/JWT/PII、Webhook/幂等、监控排错 | 补齐 Palantir 陌生代码排错（Learning Round） | 双第三方 API 拉数、清洗、入仓、支持故障恢复与告警的管道 |
| **Phase 3：应用 AI** | **W09–W12**<br/>(Day 57–84) | Claude API、Prompt 工程、结构化输出、企业 RAG（Contextual Retrieval + RBAC）、Evals、**MCP**、Agent 审批门禁、安全防注入 | `#03` `#04` `#05` `#08` `#09`<br/>+ Cookbook + Bedrock/Vertex | 100+ 文档 AI 应用 + 50 题自动 Evals 评测 + 失效分析报告 |
| **Phase 4：客户交付与求职** | **W13–W16**<br/>(Day 85–112) | Discovery 挖掘、Palantir 四层拆解、2 周切片 Scoping、Delivery Plan Pack / ROI、10 分钟 Demo、安全审查、事故通报、四轮面试 | `#10` `#11` | 端到端全真客户模拟交付 + 2–3 个毕业作品集 + 开始投递拿面试 |

---

## 二、Phase 1 逐日充实课表（W01–W04，精确到每天 3.5 小时！）

### 第 1 周（W01）：Python 工程化全通关 + Anthropic #01 & #02（覆盖 P1-U1 + P1-U2）

| 天次 | 模块 A（理论 + 官方课） | 模块 B（2 小时硬核编码产出） | 模块 C（刷题 + 复盘） | 状态 |
|---|---|---|---|---|
| **Day 01** | 文件读写、`csv.DictReader`、`list/set/dict` 基础 | 搭建环境 + 从零手写 `clean_orders.py`（读 1,050 行 CSV → `set` 去重 → 统计总额与城市 → 写 `summary.txt`） | 排掉缩进与 `NameError` + 产出 Day 01 复盘 | ✅ |
| **Day 02** | 函数重构（`def`/`return`/`__main__`）+ **`uv` 虚拟环境** + **Anthropic #01《AI 能力与局限》精讲与 3 题场景判定** | 重构 `clean_orders.py` 为 4 函数 + 解决终端代理报错装上 `httpx`/`pytest` + **手写 `github_client.py`（`httpx` + `@dataclass` + `try/except` 捕获 404/429/超时）** | 清理顶层残留代码 + 生成 Day 02 复盘 | 🔄 |
| **Day 03** | `argparse` 命令行参数设计 + **Anthropic #02《开发者 AI 素养 4D 框架》精讲与场景拆解** | 把 `github_client.py` 升级成正式 **CLI 工具**：支持批量查多个仓库、终端对齐报表、支持 `--output json/md` 导出文件与友好错误提示 | Exercism Python 赛道 3 题 + Day 03 复盘 | ⬜ |
| **Day 04** | **`pytest` 单元测试原理 + `monkeypatch`/Mock 隔离网络** + **`asyncio` 异步并发基础** | ① 给 `clean_orders.py` 和 CLI 工具补齐 **8 条 `pytest` 测试**（正常/空边界/模拟 404 与超时）；② 用 `httpx.AsyncClient` 把查询 5 个仓库改成**并发版**并实测提速对比 | 整理 `pytest` 常用断言速查 + Day 04 复盘 | ⬜ |
| **Day 05** | **脏数据防御式编程** + Git 提交规范与 `.gitignore` 安全红线 | 写一个 **脏 CSV 容错清洗升级版**（故意注入缺列、非法金额 `"N/A"`、空行、乱码、重复 ID，输出清洗报告+错误日志）；配齐 `.gitignore` 与 README，完成首次规范 `git commit` | Exercism Python 赛道 3 题 + Day 05 复盘 | ⬜ |
| **Day 06** | **Week 1 限时综合小考（模拟真实工单）** | **不看提示限时 90 分钟独立开发**：写一个拉取公开 API 分页数据 → 去重清洗 → 保存 JSON 报告的完整工具 + 写 4 条 `pytest` 全绿通过 | 代码深度 Review + 沉淀本周踩坑清单 | ⬜ |
| **Day 07** | **周复盘与自测日（2.5h）** | 盲测 [[Week01-核心闪卡自测]] 全部 10 题（错题置顶）+ 写 **150 字 Week 1 极简周报** + 预习 Week 2 PostgreSQL 讲义 | 更新 Obsidian 周进度 | ⬜ |

---

### 第 2 周（W02）：PostgreSQL 实战与性能调优（覆盖 P1-U3 + P1-U4）

| 天次 | 模块 A（理论精讲） | 模块 B（2 小时硬核实操产出） | 模块 C（刷题 + 复盘） |
|---|---|---|---|
| **Day 08** | 关系型数据库基础、主键/外键、Docker 跑 Postgres | 用 Docker 启动本地 Postgres；建 3 张业务表（`customers` / `orders` / `support_tickets`）；写脚本导入 **10,000 行模拟脏业务数据**；手写 10 条 `SELECT / WHERE / GROUP BY / HAVING` 查询 | SQLBolt 基础通关 + Day 08 复盘 |
| **Day 09** | `INNER / LEFT / FULL JOIN` 区别、子查询 vs `CTE (WITH)` | 基于本地 3 表实战库，独立写出并验证 **原计划全部 20 道业务分析 SQL**（涵盖多表连接、空值处理 `COALESCE`、留存与转化统计） | LeetCode SQL 3 题 + Day 09 复盘 |
| **Day 10** | **窗口函数深度精讲**：`ROW_NUMBER`、`RANK`、`DENSE_RANK`、`LAG`/`LEAD`、滚动求和 | 完成原计划实战题：**① 找出每个客户金额 Top 3 的订单；② 计算按日期的累计营收（Running Total）；③ 计算每笔订单与上一笔的间隔天数** | LeetCode SQL 3 题 + Day 10 复盘 |
| **Day 11** | **索引原理（B-Tree / 复合索引）与 `EXPLAIN ANALYZE` 查询计划** | 向表里灌入 **20 万行数据**；挑出 3 条全表扫描（Seq Scan）慢查询，用 `EXPLAIN ANALYZE` 记录耗时 → 设计合理索引 → 重新跑 `EXPLAIN` 产出性能提升对比报告 | 整理索引失效的 5 种常见坑 + Day 11 复盘 |
| **Day 12** | **Python + Postgres 集成（`psycopg`）**：参数化防 SQL 注入、事务与 `UPSERT` | 把 Week 1 的订单清洗脚本升级为 **CSV → 清洗 → 幂等入库 Postgres（`ON CONFLICT DO UPDATE`）**，重跑 3 次不产生重复记录，补齐集成测试 | Exercism/SQL 2 题 + Day 12 复盘 |
| **Day 13** | **Week 2 限时 SQL + 数据入库综合小考** | 限时 90 分钟：拿到一份陌生 4 表 Schema，完成 8 道复杂业务分析 SQL + 修复 2 条慢查询 | 错题复盘 + 沉淀 SQL 速查表 |
| **Day 14** | **周复盘与自测日（2.5h）** | 盲测 Phase 1 SQL 闪卡（含上周错题）+ 写 **150 字 Week 2 周报** + 预习 FastAPI & REST 讲义 | 更新 Obsidian 周进度 |

---

### 第 3 周（W03）：FastAPI 后端服务、Git/Linux 与 Anthropic #06（覆盖 P1-U5 + P1-U6）

| 天次 | 模块 A（理论 + 官方课） | 模块 B（2 小时硬核实操产出） | 模块 C（刷题 + 复盘） |
|---|---|---|---|
| **Day 15** | REST API 设计规范、HTTP 方法与状态码、FastAPI + Pydantic 校验 | 用 FastAPI 搭起 **书签/工单管理 API** 骨架：实现完整的增删改查（CRUD）接口、Pydantic 请求/响应模型、在 `/docs` 自测全通 | 写 5 条 `TestClient` 接口测试 + Day 15 复盘 |
| **Day 16** | 分页设计、API-Key Header 鉴权、限流（Rate Limit）原理 | 将 FastAPI 接入本地 Postgres 数据库；给列表接口加上 **分页（`limit` / `offset`）**、给全站加上 **`X-API-Key` 鉴权** 与 **每分钟限流保护**，用 `pytest` 测通 401/429 场景 | 整理 REST 设计检查清单 + Day 16 复盘 |
| **Day 17** | **Git 分支协作深度实战**（`branch`、`PR`、`merge` vs `rebase`）+ 轻量 TypeScript 速览 | 在本地仓库故意制造一次 **Merge Conflict** 并规范解决；写一个极简 40 行 TypeScript/HTML 页面调用你的 FastAPI（看懂前后端如何联调与 CORS） | Learn Git Branching 闯关 + Day 17 复盘 |
| **Day 18** | **Linux 终端与日志排错（FDE 现场硬功）**：`grep / awk / sed / jq / curl / SSH` | 生成一份 **10MB 模拟线上服务器 JSON 日志**；纯用命令行组合拳 5 分钟内统计出：Top 5 报错接口、P95 慢请求、某个用户的完整请求链；用 `curl + jq` 写自动化 API 冒烟测试脚本 | OverTheWire Bandit 闯 5 关 + Day 18 复盘 |
| **Day 19** | **Anthropic FDE #06《Claude Code 101》精讲与实战** | 系统练熟 Claude Code 上下文管理、代码探索与测试生成；**实战演练**：用 Claude Code 接手一个未见过的开源小仓库，快速画出架构并修 1 个小问题 | 记录 Claude Code 高效提示词 + Day 19 复盘 |
| **Day 20** | **Week 3 综合联调与加固** | 给 FastAPI 加上统一异常处理、结构化请求耗时日志、健康检查接口 `/health`；跑通全套 `pytest` + `curl/jq` 回归脚本 | 代码 Review + 清理提交 Git |
| **Day 21** | **周复盘与自测日（2.5h）** | 盲测 Phase 1 API / Git / Linux 闪卡 + 写 **150 字 Week 3 周报** + 预习 Docker & 云部署讲义 | 更新 Obsidian 周进度 |

---

### 第 4 周（W04）：Docker、云部署、Anthropic #07 与 Phase 1 通关大考（覆盖 P1-U7 + P1-U8）

| 天次 | 模块 A（理论 + 官方课） | 模块 B（2 小时硬核实操产出） | 模块 C（刷题 + 复盘） |
|---|---|---|---|
| **Day 22** | Docker 核心原理（镜像 vs 容器、层缓存、环境变量与密钥安全） | 为你的 FastAPI 编写生产级 **`Dockerfile`**（基于 `uv` 构建，体积精简，绝不打包 `.env`）；本地 build 并启动容器，用 `curl` 调通 | 检查镜像层与日志排查练习 + Day 22 复盘 |
| **Day 23** | **Docker Compose 多容器编排**（网络互通、数据卷挂载、健康检查） | 编写 `docker-compose.yml` 一键拉起 **FastAPI + PostgreSQL**；验证删掉并重启容器后数据库数据不丢失 | 整理 Docker 常用运维 15 条命令 + Day 23 复盘 |
| **Day 24** | 云基础（免费层容器部署、公网环境变量与 Secret 管理） | 把 Docker 容器 + 托管 Postgres **真正部署到公网免费层**（Render / Railway / Fly.io 其一），从自己电脑终端用 `curl` 调通公网 HTTPS 接口！ | 记录部署踩坑与排错日志 + Day 24 复盘 |
| **Day 25** | **Anthropic FDE #07《Claude Code in Action》精讲与实战** | 模拟客户临时加需求：限时 60 分钟用 Claude Code 给已上线服务安全新增一个「按状态/时间统计报表」接口 + 补齐测试 + 重新部署上线 | 复盘人机协作边界（4D 原则）+ Day 25 复盘 |
| **Day 26** | **🏆 Phase 1 通关大考（Day 1/2）** | 端到端完善你的 **Phase 1 毕业 API 项目**（公网部署 + Postgres + 鉴权分页 + 15 条全绿测试 + Docker Compose） | 压力/边界自测（空库、非法参数、超限流） |
| **Day 27** | **🏆 Phase 1 通关大考（Day 2/2）** | 编写专业级英文/中文 `README.md`（架构图、本地启动、API 示例、测试说明），录 2 分钟功能演示视频，正式推送 GitHub！ | 整理 Phase 1 技能自检表 |
| **Day 28** | **第 1 个月总复盘（3h）** | 盲测 **Phase 1 全部 12 题核心闪卡**（100% 过关才进 Phase 2！）+ 写第 1 个月总结 + 预习 Phase 2 数据工程讲义 | 更新 Obsidian 里程碑 ✅ |

---

## 三、Phase 2–4 每周高密度任务拆解（W05–W16，每开新阶段前细化到天）

> **说明**：每一周同样严格执行 **「5 天 3.5 小时高密度实战 + 1 天限时综合考 + 1 天闪卡复盘与周报」**。在进入每个新 Phase 前的周日，我会把该阶段全部 28 天的逐日任务与分类讲义同步推送到你的 Obsidian！

### Phase 2：数据与企业系统集成（W05–W08｜对标原 P2-U1 ~ U8）
- **W05（脏数据清洗 + 星型数据建模）**
  - **实战任务**：生成并清洗 **100 万行极脏 CSV**（混合日期格式、重复 ID、乱码编码、缺失值），分别用 `pandas` 和 `polars` 实现并输出耗时/内存基准报告；按 Kimball 方法论为工单/客服业务设计**星型模型（事实表 + 维度表）**并画出 ER 图。
  - **验收**：清洗前后数据质量报告 + `polars` 提速对比 + 星型模型图 + 闪卡。
- **W06（数仓、dbt 增量转换 + 任务编排）**
  - **实战任务**：将数据入仓（DuckDB + BigQuery/Snowflake 免费试用其一）；完成 **dbt Fundamentals** 核心并写 3 个报表模型，将其中 1 个改造为 **增量加载（Incremental）**；用 Airflow 或 Dagster 编排每日 DAG，**故意制造失败观察自动重试，再执行一次历史回刷（Backfill）**。
  - **验收**：可运行的 DAG + 增量 SQL 对比 + 故障重试/回刷截图 + 闪卡。
- **W07（认证安全 + 企业集成模式）**
  - **实战任务**：跑通沙盒 **OAuth 2.0 授权码流程**并安全存储 Token；手解 JWT 讲清 Header/Payload/Signature；落地 **PII 敏感信息本地脱敏模块**；手写一个 **带签名验证 + 幂等去重的 Webhook 接收器**（Stripe 标准）和一个 **带指数退避+抖动（Jitter）的防重复建单客户端**。
  - **验收**：Webhook 重放攻击测试通过 + 客户端断网重试不重复建单测试通过 + 闪卡。
- **W08（可观测性 + 客户沙盒系统 + Palantir 排错 + 🏆 Phase 2 Exit Test）**
  - **实战任务**：给管道加上 JSON 结构化日志（`run_id`、输入输出行数、耗时、错误）和告警，**故意搞坏管道，练习仅靠日志定位根因**；对接 Salesforce/Slack/Zendesk 沙盒实现 100 条数据双向同步；做 **2 次 Palantir Learning Round（限时 45 分钟读懂陌生开源库并修 Bug）**。
  - **🏆 Phase 2 Exit Test**：交付一条**从两个第三方 API 拉数 → 清洗建模 → 入数仓 → 故障自动恢复**的完整管道 + 写明所有故障模式（Failure Modes）与恢复手册的 README。

### Phase 3：应用 AI、RAG、MCP 与评测 Evals（W09–W12｜对标原 P3-U1 ~ U8 + Anthropic #03/#04/#05/#08/#09）
- **W09（LLM 生产级 API + Prompt 工程与结构化抽取）**
  - **官方课**：**Anthropic #03 平台与模型基础**、**#04 模型选型**、**#05 Claude 平台 101** + 刷完官方 [`prompt-eng-interactive-tutorial`](https://github.com/anthropics/prompt-eng-interactive-tutorial)。
  - **实战任务**：封装高可靠 LLM 客户端（Token 计数、美金成本追踪、429 限流退避重试、3 种 Temperature 对比）；从 **20 封混乱客户邮件**提取 Pydantic 严格校验的 JSON（校验失败自动把报错塞回模型重试）；对比 Zero-shot vs Few-shot（3 示例）准确率提升。
- **W10（向量检索 + 企业级 RAG 引擎）**
  - **实战任务**：把 500 篇文档向量化入 `pgvector`，用 10 个查询实测**关键词检索 vs 语义检索**差异；搭建 **100+ 份真实 PDF 企业级 RAG**——实现 **Anthropic Contextual Retrieval（上下文检索）+ 混合检索 + Reranker 重排 + RBAC 部门权限隔离 + 精确页码/段落引用 + 查不到时严格说“不知道”**。
  - **验收**：两种切分尺寸 + 重排前后的召回率对比实验表 + 越权查询拦截测试。
- **W11（系统化评测 Evals + MCP 协议深度开发 + 可控 Agent）**
  - **官方课**：**Hamel Husain Evals 体系** + **Anthropic #08《MCP 入门》&《MCP 进阶》** + **#09《Agent 技能入门》** + 精读《Building Effective Agents》+ LangGraph。
  - **实战任务**：① 编写 **50+ 条真实业务黄金测试集** + 自动 Grader（LLM-as-a-Judge + 确定性断言），做 1 次变量优化并输出改前/改后跑分报告；② 手写一个连接本地 Postgres 与工单系统的 **自定义 MCP Server**（用 MCP Inspector 测通）；③ 构建带 2–3 个工具、硬步数上限、全链路审计日志和**高危写操作人工审批门禁（Human-in-the-Loop）**的 Agent。
- **W12（安全护栏、生产运维云部署 + 🏆 Phase 3 Exit Test）**
  - **官方课**：Skilljar 选修 **Claude with Amazon Bedrock / Google Vertex AI** + **OWASP Top 10 for LLM**。
  - **实战任务**：加上 **Prompt Caching、流式输出、Fallback 降级、Langfuse/Phoenix 追踪**，测算**每 100 次请求的平均延迟与成本**；用 **5 种真实 Prompt 注入攻击**红队测试自己的系统并加固防御。
  - **🏆 Phase 3 Exit Test**：上线基于真实文档集的企业 AI 应用 + 50 题自动 Evals 套件 + **一份坦诚写明“它在哪里会失效以及为什么”的技术失效分析报告**。

### Phase 4：客户交付、作品集与 FDE 面试冲刺（W13–W16｜对标原 P4-U1 ~ U8 + Anthropic #10/#11，**第 13 周起同步投简历！**）
- **W13（Discovery 挖掘 + 问题拆解 + 简历定稿开投）**
  - **官方课**：**Anthropic #10《交付方法论》上（场景筛选 & 基线 Baseline）** + *The Mom Test* + **Palantir 四层问题拆解法（Mission → User → Data → System）**。
  - **实战任务**：由我扮演挑剔的业务 VP，陪你跑 **2 次 30 分钟全真 Discovery 模拟对话**并复盘“说 vs 听”比例；把 3 个模糊技术需求改写为带基线指标的业务问题；写出 1 页纸可签字成功标准文档；**定稿简历（结果数字导向），开始投递 FDE / Solutions Engineer / Applied AI Engineer！**
- **W14（Scoping 范围界定 + Delivery Plan Pack + 书面沟通）**
  - **官方课**：**Anthropic #10《交付方法论》下（Pilot 试点计划 & ROI 计分卡）** + *Shape Up* + *金字塔原理*。
  - **实战任务**：产出标准 **《Enterprise Pilot Delivery Plan Pack》**（2 周最小切口 Wedge、明确 Out-of-Scope、上线 Eval 红线、ROI 计分卡）；演练一次优雅拒绝客户中途加需求；写 3 份 <150 字高管周报 + 3 句大白话讲清技术取舍。
- **W15（故事化 Demo + 干系人推广 + 安全审查与事故通报）**
  - **官方课**：**Anthropic #11《推动企业规模化采用 Claude》（分波次上线 & 内部 Champion）**。
  - **实战任务**：用客户真实数据打磨 **10 分钟故事化 Demo**，排练两次并录屏复盘；画干系人地图（Champion / Blocker / 买单人）；**由我扮演严苛 CISO 陪你过一次全真安全与 IT 审查**；写 1 份数据故障客户通报（发生什么/影响面/行动/下次更新时间）+ 1 份带证据的产品反馈需求单。
- **W16（毕业作品集终极包装 + 🏆 Phase 4 Exit Test + 四轮 FDE 面试高强度模拟）**
  - **毕业作品集（选 2–3 个包装成 FDE 现场交付报告）**：强烈推荐 **① 智能工单分诊系统（融合你之前存起来的工单构想）+ ② 100+ PDF 合同/制度带 Evals 问答引擎**，每个项目配齐架构图 + 2 分钟 Demo 视频 + Evals 跑分 + “生产踩坑与修复记录”。
  - **🏆 Phase 4 Exit Test + 四轮面试模拟**：完整跑通一次模拟客户交付（Discovery → Scope → Build → Demo → Retro），并高强度模拟 **Coding / 系统与集成设计 / Palantir Decomposition / 客户场景急救** 四大轮次！

---

## 四、总进度追踪看板

| 周次 | 所属阶段 | 本周硬核里程碑 | 状态 |
|---|---|---|---|
| **W01** | Phase 1 | CSV 清洗 + `uv` + 高可靠 CLI + `pytest` 8 测试 + 异步并发 + Anthropic #01/#02 | 🔄 进行中（Day 02） |
| **W02** | Phase 1 | Docker Postgres + 20 道 SQL + 窗口函数 + 20 万行索引调优 + Python 幂等入库 | ⬜ |
| **W03** | Phase 1 | FastAPI（CRUD/分页/鉴权/限流）+ Git 冲突 + 10MB 日志排错 + Anthropic #06 | ⬜ |
| **W04** | Phase 1 | Docker Compose + 公网云部署 + Anthropic #07 + **🏆 Phase 1 Exit Test** | ⬜ |
| **W05** | Phase 2 | 百万行脏数据 `pandas` vs `polars` + Kimball 星型模型 | ⬜ |
| **W06** | Phase 2 | 数仓 + dbt 增量更新 + Airflow/Dagster 重试与回刷 | ⬜ |
| **W07** | Phase 2 | OAuth 2.0 + JWT + PII 脱敏 + Webhook 验签幂等 + 退避重试 | ⬜ |
| **W08** | Phase 2 | 日志告警排错 + 客户沙盒双向同步 + Palantir 排错 + **🏆 Phase 2 Exit Test** | ⬜ |
| **W09** | Phase 3 | Anthropic #03/#04/#05 + 生产级 LLM 客户端 + 20 邮件结构化提取 | ⬜ |
| **W10** | Phase 3 | `pgvector` + 100+ PDF 企业 RAG（Contextual Retrieval + RBAC + 溯源拒答） | ⬜ |
| **W11** | Phase 3 | 50 题 Evals 体系 + **Anthropic #08 MCP Server** + **#09 Agent Skills** + 人工审批门禁 | ⬜ |
| **W12** | Phase 3 | Caching/监控 + OWASP 注入攻防 + Bedrock/Vertex + **🏆 Phase 3 Exit Test** | ⬜ |
| **W13** | Phase 4 | Discovery 模拟 + Anthropic #10(上) + Palantir 拆解 + **开始投简历** | ⬜ |
| **W14** | Phase 4 | Delivery Plan Pack / ROI + Anthropic #10(下) + 拒绝蔓延 + 书面汇报 | ⬜ |
| **W15** | Phase 4 | 10 分钟故事 Demo + Anthropic #11 推广 + 安全审查 + 事故通报 | ⬜ |
| **W16** | Phase 4 | Capstone 交付报告包装 + **🏆 Phase 4 Exit Test** + 四轮 FDE 面试冲刺 | ⬜ |
