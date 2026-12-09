# 小美商城 AI 客服 Agent（RAG + 三工具协同 + MCP 2.x + 权限安全）

一个面向电商售后场景的全栈 AI 智能体（Agent）实战项目，打通了 **文档解析切片 → 中文向量检索（RAG）→ 20 题分层评测与错误分析 → 原生三工具并发 Agent Loop → MCP 2.x 标准服务封装 → 后端防越权门禁 → FastAPI 网页界面 → 阿里云 Nginx 公网部署** 完整交付闭环。

- 🌐 **公网在线体验**：`http://39.96.70.164/agent/` *(需在页面右上角输入体验口令)*

---

## 核心架构与工程亮点

### 1. 原生三工具协同智能体（`agent.py`）
- 不依赖黑盒编排框架，基于 DeepSeek / OpenAI Function Calling 原生手写 `Agent Loop`（含最大 5 轮防死循环保护）。
- 支持多工具并发调度与确定性计算分工：
  1. `get_order`：连接 MySQL 8.4 查询商品、签收状态与物流单号；
  2. `search_policy`：从 Chroma 中文向量库检索退换货与售后时效规则；
  3. `calc_shipping`：将自然语言提取出的金额、省份与货到付款参数交给 Python 确定性函数精准计算运费，避免大模型心算误差。

### 2. MCP 2.x 标准协议服务（`mcp_server.py`）
- 基于官方 `mcp 2.x`（`MCPServer`）将商城订单查询与运费计算封装为即插即用的标准 MCP Server，支持任意兼容 MCP 的客户端零配置自动发现工具 Schema 并安全调用。

### 3. 中文文档 RAG 与评测驱动优化（`chunk.py` / `store.py` / `eval.csv` / `eval_report.md`）
- 按章节大标题进行上下文切片（Contextual Chunking），切换中文向量模型 `BAAI/bge-small-zh-v1.5`。
- 构建 20 题分层评测集（基础直查 + 条件推理 + 文档外防编造），核心结论命中率 **20 / 20**、文档外幻觉率 **0%**；通过控制变量优化提示词，补齐「以一换一」「往返运费」「单笔订单实付」等关键业务限定词。

### 4. 企业级安全护栏与低配云端部署（`orders.py` / `server.py`）
- **防提示词注入越权（Prompt Injection）**：`current_user` 由后端会话状态强制注入，不暴露给 LLM 工具参数，物理阻断冒充他人或管理员套取订单隐私。
- **防 SQL 注入 & 公网防刷**：全量参数化 SQL 查询；公网接口配备体验口令校验。
- **2 核 2G 阿里云 Linux 部署**：设计同接口轻量检索层避免重型模型 OOM，通过 Nginx `/agent/` 路径反向代理分流与针对性 CSP 安全头适配，实现单机多站点共存及 7×24 小时常驻运行。

---

## 核心文件说明

| 文件 | 职责说明 |
| :--- | :--- |
| `chunk.py` | 解析《退换货.pdf》并按章节标题生成带上下文的规则切片 |
| `store.py` | 加载中文向量模型 `bge-small-zh-v1.5` 并持久化写入 Chroma |
| `orders.py` | MySQL 8.4 订单查询与后端登录账号归属权强校验 |
| `agent.py` | 三工具（查订单 + 查规则 + 算运费）并发 Agent Loop 核心引擎 |
| `mcp_server.py` | 基于 `MCP 2.x` 封装的标准工具服务端 |
| `server.py` | FastAPI 后端 API 与内置聊天前端（支持账号切换、口令校验与工具轨迹可视化） |
| `eval.csv` / `run_eval.py` / `eval_report.md` | 20 题分层评测数据集、批量评测脚本与错误归因报告 |
