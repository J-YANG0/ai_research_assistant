"""
AI 科研助理 - Streamlit 程序入口
运行命令: streamlit run main.py
"""

import streamlit as st
from config import APP_TITLE, APP_ICON

# 页面基础配置
st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout="wide",
)

# 侧边栏
with st.sidebar:
    st.title(f"{APP_ICON} {APP_TITLE}")
    st.markdown("---")
    st.markdown("基于多 Agent 协作的科研辅助平台")
    st.markdown("##### 功能模块")
    st.markdown("- 🏠 首页仪表盘")
    st.markdown("- 🤖 Agent 工作台")
    st.markdown("- 📚 文献管理")
    st.markdown("- ✍️ 写作助手")

# 主页面内容
st.title(f"{APP_ICON} {APP_TITLE}")
st.markdown("### 欢迎使用 AI 科研助理")
st.markdown("请从左侧导航栏选择功能模块开始使用。")

st.info("💡 **快速开始**：前往「Agent 工作台」输入研究课题，AI 将自动完成课题调研、文献检索和论文大纲撰写。")
