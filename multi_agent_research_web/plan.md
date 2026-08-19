# AI Research Assistant — 分步实现计划

## 概述
基于计划书 1.md，从零实现完整的多 Agent 科研助理 Web 平台。
- **模型**：Qwen2.5-7B-Instruct，通过硅基流动 SiliconFlow 调用（OpenAI 兼容接口）
- **Embedding**：BAAI/bge-large-zh-v1.5（硅基流动）
- **技术栈**：CrewAI + LangChain + Chroma + Streamlit + OpenAI SDK

---

## Phase 1：项目初始化与环境搭建
1. 创建项目目录结构（按计划书的标准化目录）
2. 编写 `requirements.txt`（明确每个依赖的作用）
3. 编写 `.env.example` 和 `config.py`（配置管理）
4. 验证 Python 环境 + 安装依赖

## Phase 2：LLM 客户端封装
1. 实现 `core/llm.py` — 封装 OpenAI SDK 调用 MiMo v2.5Pro
2. 验证模型连通性（写一个简单测试脚本）

## Phase 3：三类 Agent 定义
1. 实现 `agents/research_agent.py` — 课题调研 Agent
2. 实现 `agents/paper_agent.py` — 文献检索 Agent
3. 实现 `agents/writer_agent.py` — 论文撰写 Agent
4. 编写 Agent 的 system prompt（这是核心竞争力）

## Phase 4：工具层实现
1. 实现 `tools/search_tools.py` — 联网搜索工具
2. 实现 `tools/literature_tools.py` — PDF 解析工具
3. 自定义工具注册到 CrewAI

## Phase 5：Agent 任务调度
1. 实现 `core/agent_manager.py` — CrewAI Crew 编排
2. 串联三类 Agent 的任务流水线
3. 端到端测试：输入课题 → 输出论文大纲

## Phase 6：RAG 知识库
1. 实现 `core/rag.py` — Chroma 向量数据库集成
2. PDF 上传 → 文本提取 → 向量化 → 入库
3. RAG 检索问答功能

## Phase 7：Streamlit Web 界面
1. `pages/Dashboard.py` — 首页仪表盘
2. `pages/Agent_Workbench.py` — Agent 运行工作台（核心页面）
3. `pages/Literature_Management.py` — 文献管理
4. `pages/Writing_Assistant.py` — 写作助手
5. `main.py` — 入口 + 导航

## Phase 8：联调优化
1. 全链路联调测试
2. 错误处理与边界情况
3. README 完善

---

## 目录结构
```
ai_research_assistant/
├── main.py
├── config.py
├── requirements.txt
├── .env.example
├── agents/
│   ├── __init__.py
│   ├── research_agent.py
│   ├── paper_agent.py
│   └── writer_agent.py
├── core/
│   ├── __init__.py
│   ├── llm.py
│   ├── rag.py
│   └── agent_manager.py
├── tools/
│   ├── __init__.py
│   ├── literature_tools.py
│   └── search_tools.py
├── pages/
│   ├── __init__.py
│   ├── Dashboard.py
│   ├── Agent_Workbench.py
│   ├── Literature_Management.py
│   └── Writing_Assistant.py
├── utils/
│   ├── __init__.py
│   └── helpers.py
└── data/                  # Chroma 向量库存储目录
```
