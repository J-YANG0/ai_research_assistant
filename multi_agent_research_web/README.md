# AI Research Assistant — 多 Agent 科研助理

> 基于 CrewAI 多智能体协作 + RAG 知识库的一站式科研辅助 Web 平台
> 输入研究主题，AI 自动完成研究规划、文献检索、文献解析、论文大纲撰写全链路工作

## 核心功能

| 功能模块 | 说明 |
|---|---|
| 🤖 **多 Agent 流水线** | Research Agent → Paper Agent → Writer Agent 顺序协作 |
| 📚 **RAG 文献问答** | 上传 PDF 文献，基于 Chroma 向量库进行语义检索问答 |
| ✍️ **写作助手** | 自动生成摘要、引言、文献综述等论文章节 |
| 📊 **工作台可视化** | Streamlit 界面实时展示 Agent 执行过程 |

## 技术栈

| 层级 | 技术 | 作用 |
|---|---|---|
| Web 前端 | Streamlit | 交互式 AI 网页 |
| 多智能体 | CrewAI + LangChain | Agent 编排、任务拆分 |
| 大语言模型 | 硅基流动 API（Qwen2.5-7B-Instruct） | 文本生成 |
| 向量数据库 | ChromaDB | 文档语义检索 |
| 文档处理 | PyPDF2 | PDF 文本提取 |
| Embedding | BAAI/bge-large-zh-v1.5 | 文本向量化 |

## 快速启动

### 1. 克隆项目

```bash
git clone https://github.com/J-YANG0/ai_research_assistant.git
cd ai_research_assistant
```

### 2. 创建虚拟环境

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 配置 API Key

复制 `.env.example` 为 `.env`，填入你的硅基流动 API Key：

```bash
cp .env.example .env
```

```env
SILICONFLOW_API_KEY=sk-你的key
LLM_MODEL_NAME=Qwen/Qwen2.5-7B-Instruct
LLM_BASE_URL=https://api.siliconflow.cn/v1
```

API Key 获取地址：https://cloud.siliconflow.cn/account/ak

### 5. 启动

```bash
streamlit run main.py
```

访问 http://localhost:8501

## 项目结构

```
├── main.py                    # Streamlit 入口
├── config.py                  # 全局配置
├── requirements.txt           # 依赖清单
├── .env.example               # 环境变量模板
├── agents/                    # Agent 定义
│   ├── research_agent.py      # 课题调研 Agent
│   ├── paper_agent.py         # 文献检索 Agent
│   └── writer_agent.py        # 论文撰写 Agent
├── core/                      # 核心模块
│   ├── llm.py                 # LLM 客户端封装
│   ├── rag.py                 # RAG 向量检索
│   └── agent_manager.py       # Agent 任务调度
├── tools/                     # 工具集
│   ├── search_tools.py        # 学术文献搜索
│   └── literature_tools.py    # PDF 解析工具
├── pages/                     # Streamlit 页面
│   ├── Dashboard.py           # 首页仪表盘
│   ├── Agent_Workbench.py     # Agent 工作台
│   ├── Literature_Management.py # 文献管理
│   └── Writing_Assistant.py   # 写作助手
└── data/                      # 数据目录（Chroma 向量库）
```

## 使用流程

1. **启动应用** → `streamlit run main.py`
2. **上传文献** → 进入「文献管理」页面上传 PDF
3. **课题调研** → 进入「Agent 工作台」输入研究课题
4. **AI 自动处理** → 三个 Agent 依次执行
5. **查看结果** → 获取论文大纲和参考文献
6. **知识问答** → 基于已上传文献进行 RAG 问答

## 开发者

**杨俊杰** | 广东工商职业技术大学 · 软件工程

- GitHub: [J-YANG0](https://github.com/J-YANG0)
- 邮箱: 1399466279@qq.com

## 开源协议

MIT © 2026 Yang Junjie
