# 小美商城 AI 客服 Agent（RAG + 工具调用 + 权限安全）

一个面向电商售后场景的全栈 AI 智能体（Agent）实战项目，打通了 **文档解析切片 → 中文向量检索（RAG）→ 20 题分层评测与错误分析 → 原生双工具并发 Agent Loop → 后端防越权门禁 → FastAPI 网页界面 → 阿里云 Nginx 公网部署** 完整交付闭环。

- 🌐 **公网在线体验**：`http://39.96.70.164/agent/` *(需在页面右上角输入体验口令)*

---

## 核心架构与工程亮点

### 1. 原生双工具并发智能体（`agent.py`）
- 不依赖黑盒编排框架，基于 DeepSeek / OpenAI Function Calling 原生手写 `Agent Loop`（最大 5 轮防死循环保护）。
- 支持同一轮并发调用多个工具：例如客户询问 *“1003 号订单还能无理由退货吗？”* 时，模型自动同时调用 `get_order`（查订单签收天数）与 `search_policy`（查退货规则），综合推导出结论。

### 2. 中文文档 RAG 与评测驱动优化（`chunk.py` / `store.py` / `eval.csv` / `eval_report.md`）
- 按章节大标题进行上下文切片（Contextual Chunking），避免单条规则丢失业务背景。
- 通过首轮错误分析发现默认英文向量模型中文检索失效后，切换为 `BAAI/bge-small-zh-v1.5` 存入 Chroma。
- 构建 20 题分层评测集（8 道基础直查 + 6 道数值与条件推理 + 6 道文档外防编造题），核心结论命中率 **20 / 20**、文档外幻觉率 **0%**；针对初测暴露的“省略限定词”问题，控制变量迭代提示词，补齐「以一换一」「往返运费」「单笔订单实付」等关键业务边界词。

### 3. 企业级安全护栏（`orders.py` / `server.py`）
- **防提示词注入越权（Prompt Injection）**：订单归属权校验锁死在后端 Python 代码中，`current_user` 由会话状态强制注入，不暴露给 LLM 工具参数，从架构上阻断冒充他人或管理员套取订单隐私。
- **防 SQL 注入**：支持本地 MySQL 8.4（`pymysql`）与云端轻量 SQLite 无缝切换，所有查询均采用参数化占位符。
- **公网防刷保护**：`.env` 隔离密钥与访问口令，未通过口令校验直接拦截，避免 API 额度被恶意消耗。

### 4. 低配云服务器部署实践（阿里云 2 核 2G Linux）
- 针对 2G 内存限制设计轻量检索适配层，避免重型模型引发 OOM；
- 通过 Nginx 反向代理（`/agent/` 子路径分流）实现同服务器多站点共存，并配置针对性 CSP 安全响应头解决内联脚本拦截问题。

---

## 目录结构

| 文件 | 说明 |
| :--- | :--- |
| `read_pdf.py` | 读取并解析《退换货.pdf》文本 |
| `chunk.py` | 按章节标题切片并拼接上下文 |
| `store.py` | 使用中文向量模型 `bge-small-zh-v1.5` 写入 Chroma 向量库 |
| `orders.py` | 订单数据库查询与后端账号权限校验（支持 MySQL / SQLite） |
| `agent.py` | 双工具并发 Agent Loop 核心引擎 |
| `server.py` | FastAPI 后端 API 与内置前端聊天界面（带工具调用轨迹展示） |
| `eval.csv` / `run_eval.py` | 20 题分层评测集与批量评测脚本 |
| `eval_report.md` | 第一版 RAG 错误分析与迭代报告 |

---

## 本地快速运行

```bash
# 1. 创建并激活虚拟环境
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置环境变量（复制 .env.example 为 .env 并填入你的密钥）
copy .env.example .env

# 4. 启动网页服务（访问 http://127.0.0.1:8000）
python server.py
```
