"""
文献管理页面
- 上传 PDF 文献
- 解析入库（Chroma 向量库）
- 基于文献的 RAG 问答
"""

import streamlit as st
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

st.set_page_config(page_title="文献管理 - AI 科研助理", page_icon="📚", layout="wide")

st.title("📚 文献管理")
st.markdown("上传 PDF 科研文献，自动解析入库，支持基于文献的智能问答。")
st.markdown("---")

# ====== 左右分栏 ======
col_upload, col_query = st.columns(2)

# ---- 左栏：文献上传 ----
with col_upload:
    st.markdown("### 📤 上传文献")

    uploaded_file = st.file_uploader(
        "选择 PDF 文件",
        type=["pdf"],
        help="上传后会自动提取文本、分块、向量化并存入 Chroma 知识库",
    )

    if uploaded_file is not None:
        st.markdown(f"**文件名：** {uploaded_file.name}")
        st.markdown(f"**文件大小：** {uploaded_file.size / 1024:.1f} KB")

        if st.button("📥 解析并入库", type="primary", use_container_width=True):
            with st.spinner("正在解析 PDF 并入库..."):
                try:
                    # 保存到 data/ 目录
                    data_dir = os.path.join(os.path.dirname(__file__), "..", "data")
                    os.makedirs(data_dir, exist_ok=True)
                    file_path = os.path.join(data_dir, uploaded_file.name)

                    with open(file_path, "wb") as f:
                        f.write(uploaded_file.getbuffer())

                    # 调用 RAG 入库
                    from core.rag import add_document

                    result = add_document(file_path)
                    st.success(f"✅ {result}")

                except Exception as e:
                    st.error(f"❌ 入库失败：{e}")

    # 显示当前知识库状态
    st.markdown("---")
    st.markdown("### 📊 知识库状态")
    try:
        from core.rag import get_or_create_collection

        collection = get_or_create_collection()
        doc_count = collection.count()
        st.metric("已入库文档片段数", doc_count)
    except Exception as e:
        st.warning(f"无法读取知识库状态：{e}")

# ---- 右栏：RAG 问答 ----
with col_query:
    st.markdown("### 🔍 文献问答")
    st.markdown("基于已入库的文献内容进行智能问答。")

    question = st.text_area(
        "请输入你的问题：",
        placeholder="例如：这些文献中关于 AI 教育应用有哪些主要发现？",
        height=100,
    )

    if st.button("💬 提问", type="primary", use_container_width=True):
        if not question.strip():
            st.warning("⚠️ 请先输入问题！")
        else:
            with st.spinner("正在检索文献并生成回答..."):
                try:
                    from core.rag import rag_query

                    answer = rag_query(question)
                    st.markdown("---")
                    st.markdown("### 📝 回答")
                    st.markdown(answer)

                except Exception as e:
                    st.error(f"❌ 问答失败：{e}")

# 使用说明
with st.expander("📖 使用说明"):
    st.markdown("""
    **文献管理流程：**

    1. **上传 PDF** → 点击左侧「上传文献」区域选择文件
    2. **解析入库** → 点击「解析并入库」按钮，系统会自动：
       - 提取 PDF 文本内容
       - 将文本切成 500 字的小段（相邻段落有 100 字重叠）
       - 每段通过 Embedding 模型转为向量
       - 存入 Chroma 向量数据库
    3. **文献问答** → 在右侧输入问题，系统会：
       - 将问题向量化
       - 在知识库中检索最相关的 3 个片段
       - 让 LLM 基于这些片段生成回答
    """)
