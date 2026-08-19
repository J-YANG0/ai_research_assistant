"""
全局配置管理
- 从 .env 文件读取环境变量
- 集中管理所有可配置参数
"""

import os
from dotenv import load_dotenv

# 加载 .env 文件中的环境变量

# 改成（显式指定 .env 文件路径）：
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))



# ============================================================
# 大模型配置（小米 MiMo）
# ============================================================

# MiMo API Key
MIMO_API_KEY = os.getenv("MIMO_API_KEY", "")

# LLM 模型名称
LLM_MODEL_NAME = os.getenv("LLM_MODEL_NAME", "mimo-v2.5-pro")

# LLM API 基础地址
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "https://token-plan-cn.xiaomimimo.com/v1")

# 生成参数
LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0.7"))
LLM_MAX_TOKENS = int(os.getenv("LLM_MAX_TOKENS", "2048"))


# ============================================================
# Embedding 配置（硅基流动）
# ============================================================

# 硅基流动 API Key（仅用于 Embedding）
SILICONFLOW_API_KEY = os.getenv("SILICONFLOW_API_KEY", "")


# ============================================================
# Chroma 向量数据库配置
# ============================================================

# 向量库存储路径
CHROMA_PERSIST_DIR = os.path.join(os.path.dirname(__file__), "data", "chroma_db")

# 默认 Embedding 模型（硅基流动平台可用模型）
EMBEDDING_MODEL = "BAAI/bge-large-zh-v1.5"


# ============================================================
# Streamlit 页面配置
# ============================================================

APP_TITLE = "AI 科研助理"
APP_ICON = "🤖"
