"""
写作助手页面
- 基于文献资料辅助生成论文内容
- 支持生成摘要、引言、文献综述等
"""

import streamlit as st
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from core.llm import chat

st.set_page_config(page_title="写作助手 - AI 科研助理", page_icon="✍️", layout="wide")

st.title("✍️ 写作助手")
st.markdown("基于已有资料，辅助生成论文各章节内容。")
st.markdown("---")

# ====== 写作模式选择 ======
mode = st.selectbox(
    "📝 选择写作模式：",
    ["生成论文摘要", "生成引言", "生成文献综述", "优化段落表达", "自定义写作任务"],
)

st.markdown("---")

# ====== 输入区域 ======
col_input, col_output = st.columns(2)

with col_input:
    st.markdown("### 📥 输入")

    # 研究课题（通用输入）
    research_topic = st.text_input(
        "研究课题：",
        placeholder="例如：大语言模型在教育领域的应用研究",
    )

    # 根据不同模式显示不同输入框
    if mode == "生成论文摘要":
        key_points = st.text_area(
            "研究要点（简要描述你的研究内容和发现）：",
            placeholder="例如：本研究探讨了 LLM 在个性化教学中的应用，通过实验验证了...",
            height=150,
        )

    elif mode == "生成引言":
        background = st.text_area(
            "研究背景：",
            placeholder="例如：随着大语言模型的快速发展，其在教育领域的应用日益广泛...",
            height=150,
        )

    elif mode == "生成文献综述":
        literature_list = st.text_area(
            "文献列表（每行一篇，格式：作者, 年份, 标题, 主要结论）：",
            placeholder="例如：\n张三, 2024, LLM教育应用综述, 发现LLM能显著提升学习效率\n李四, 2023, AI辅助教学研究, 提出了新的AI教学框架",
            height=150,
        )

    elif mode == "优化段落表达":
        original_text = st.text_area(
            "需要优化的段落：",
            placeholder="粘贴你写好的段落，AI 会帮你优化表达...",
            height=150,
        )

    else:  # 自定义
        custom_instruction = st.text_area(
            "写作要求：",
            placeholder="详细描述你希望 AI 帮你写什么内容...",
            height=150,
        )

    generate_button = st.button("✍️ 生成内容", type="primary", use_container_width=True)

with col_output:
    st.markdown("### 📤 输出")

    if generate_button:
        if not research_topic.strip():
            st.warning("⚠️ 请先输入研究课题！")
        else:
            with st.spinner("AI 正在撰写中..."):
                try:
                    # 根据模式构造 prompt
                    if mode == "生成论文摘要":
                        system_prompt = "你是一位学术论文写作专家。请根据用户提供的研究课题和要点，生成一段规范的学术论文摘要（200-300字），包含研究目的、方法、结果和结论。"
                        user_message = f"研究课题：{research_topic}\n\n研究要点：{key_points}"

                    elif mode == "生成引言":
                        system_prompt = "你是一位学术论文写作专家。请根据用户提供的研究课题和背景，撰写一段学术论文引言（300-500字），包含研究背景、研究问题、研究意义和论文结构概述。"
                        user_message = f"研究课题：{research_topic}\n\n研究背景：{background}"

                    elif mode == "生成文献综述":
                        system_prompt = "你是一位学术论文写作专家。请根据用户提供的文献列表，撰写一段文献综述（400-600字），对文献进行分类评述，指出研究现状和不足。"
                        user_message = f"研究课题：{research_topic}\n\n文献列表：\n{literature_list}"

                    elif mode == "优化段落表达":
                        system_prompt = "你是一位学术论文写作专家。请优化用户提供的段落，使其更符合学术写作规范，保持原意的同时提升表达的准确性和流畅性。给出优化后的版本，并简要说明修改理由。"
                        user_message = f"研究课题：{research_topic}\n\n原始段落：{original_text}"

                    else:  # 自定义
                        system_prompt = "你是一位学术论文写作专家。请根据用户的要求完成写作任务，确保内容符合学术规范。"
                        user_message = f"研究课题：{research_topic}\n\n写作要求：{custom_instruction}"

                    result = chat(user_message, system_prompt=system_prompt)
                    st.markdown(result)

                except Exception as e:
                    st.error(f"❌ 生成失败：{e}")
    else:
        st.info("👈 在左侧输入内容后，点击「生成内容」按钮即可。")

# 使用说明
with st.expander("📖 使用说明"):
    st.markdown("""
    **写作助手支持 5 种模式：**

    | 模式 | 说明 |
    |---|---|
    | 生成论文摘要 | 根据研究要点生成规范的学术摘要 |
    | 生成引言 | 根据研究背景撰写论文引言 |
    | 生成文献综述 | 根据文献列表撰写文献综述 |
    | 优化段落表达 | 优化学术写作风格和表达 |
    | 自定义写作任务 | 自由描述你的写作需求 |

    **使用建议：**
    - 输入越详细，生成质量越高
    - 生成后建议人工审核和修改
    - 可多次生成，挑选最满意的版本
    """)
