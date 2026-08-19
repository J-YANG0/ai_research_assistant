"""
首页仪表盘
- 展示项目概览和使用统计
"""

import streamlit as st

st.set_page_config(page_title="仪表盘 - AI 科研助理", page_icon="🏠", layout="wide")

st.title("🏠 首页仪表盘")
st.markdown("---")

# 功能介绍卡片
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 🤖 Agent 工作台")
    st.markdown("输入研究课题，AI 自动完成课题调研、文献检索、论文大纲撰写。")
    st.markdown("👉 前往左侧导航栏进入")

with col2:
    st.markdown("### 📚 文献管理")
    st.markdown("上传 PDF 文献，自动解析入库，支持基于文献的智能问答。")
    st.markdown("👉 前往左侧导航栏进入")

with col3:
    st.markdown("### ✍️ 写作助手")
    st.markdown("基于已有文献资料，辅助生成论文摘要、引言等章节。")
    st.markdown("👉 前往左侧导航栏进入")

st.markdown("---")

# 使用流程
st.markdown("### 📋 使用流程")
st.markdown("""
1. **上传文献** → 前往「文献管理」上传 PDF 科研论文
2. **课题调研** → 前往「Agent 工作台」输入研究课题
3. **AI 自动处理** → Research Agent 调研 → Paper Agent 检索 → Writer Agent 撰写
4. **查看结果** → 获取结构化论文大纲和参考文献
5. **知识问答** → 基于已上传文献进行 RAG 检索问答
""")

st.markdown("---")
st.markdown("##### 技术栈：CrewAI + LangChain + Chroma + Streamlit + SiliconFlow MiMo")
