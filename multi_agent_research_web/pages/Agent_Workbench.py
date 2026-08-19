"""
Agent 运行工作台（核心页面）
- 输入研究课题
- 启动多 Agent 流水线
- 实时展示执行过程和结果
"""

import streamlit as st
import sys
import os
import json
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

st.set_page_config(page_title="Agent 工作台 - AI 科研助理", page_icon="🤖", layout="wide")

st.title("🤖 Agent 工作台")
st.markdown("输入研究课题，AI 将自动完成 **课题调研 → 文献检索 → 论文大纲撰写** 全流程。")
st.markdown("---")

# 输入区域
topic = st.text_input(
    "📝 请输入研究课题：",
    placeholder="例如：大语言模型在教育领域的应用研究",
)

col1, col2 = st.columns([1, 4])
with col1:
    run_button = st.button("🚀 启动 Agent 流水线", type="primary", use_container_width=True)

st.markdown("---")

# 执行区域
if run_button:
    if not topic.strip():
        st.warning("⚠️ 请先输入研究课题！")
    else:
        st.info(f"📋 研究课题：**{topic}**")
        st.markdown("---")

        # 用容器展示执行过程
        with st.spinner("🤖 Agent 流水线运行中，请稍候（预计需要 1-3 分钟）..."):
            try:
                from core.agent_manager import run_crewai_pipeline

                result = run_crewai_pipeline(topic)

                st.markdown("---")
                st.success("✅ Agent 流水线执行完成！")
                st.markdown("### 📄 研究成果")
                st.markdown(str(result))

                # 保存结果到 JSON 文件
                results_dir = os.path.join(os.path.dirname(__file__), "..", "data", "research_results")
                os.makedirs(results_dir, exist_ok=True)
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                safe_topic = topic[:30].replace("/", "_").replace("\\", "_")
                filename = f"{timestamp}_{safe_topic}.json"
                filepath = os.path.join(results_dir, filename)

                save_data = {
                    "topic": topic,
                    "timestamp": datetime.now().isoformat(),
                    "result": str(result),
                }
                with open(filepath, "w", encoding="utf-8") as f:
                    json.dump(save_data, f, ensure_ascii=False, indent=2)

                st.info(f"📁 结果已保存到：`data/research_results/{filename}`")

            except Exception as e:
                error_msg = str(e)
                st.error(f"❌ 执行出错：{error_msg[:200]}")

                if "401" in error_msg or "invalid" in error_msg.lower():
                    st.markdown("**原因：** API Key 无效或已过期")
                    st.markdown("→ 检查 `.env` 文件中的 `SILICONFLOW_API_KEY`")
                elif "timeout" in error_msg.lower() or "connection" in error_msg.lower():
                    st.markdown("**原因：** 网络连接超时")
                    st.markdown("→ 检查网络，或开启 VPN 后重试")
                elif "model" in error_msg.lower() and "not exist" in error_msg.lower():
                    st.markdown("**原因：** 模型名称不存在")
                    st.markdown("→ 检查 `.env` 文件中的 `LLM_MODEL_NAME`")
                else:
                    st.markdown("**可能的原因：**")
                    st.markdown("- API Key 未配置或已过期")
                    st.markdown("- 网络无法访问硅基流动 API")
                    st.markdown("- 请检查 `.env` 文件中的 `SILICONFLOW_API_KEY`")

# 历史记录
st.markdown("---")
st.markdown("### 📂 历史研究记录")

results_dir = os.path.join(os.path.dirname(__file__), "..", "data", "research_results")
if os.path.exists(results_dir):
    files = sorted(os.listdir(results_dir), reverse=True)
    if files:
        for f in files[:5]:  # 最多显示 5 条
            if f.endswith(".json"):
                filepath = os.path.join(results_dir, f)
                with open(filepath, "r", encoding="utf-8") as file:
                    data = json.load(file)
                with st.expander(f"📋 {data.get('topic', '未知课题')}  ({data.get('timestamp', '')[:10]})"):
                    st.markdown(str(data.get("result", "无内容")))
    else:
        st.info("暂无历史记录。运行 Agent 流水线后会自动保存。")
else:
    st.info("暂无历史记录。运行 Agent 流水线后会自动保存。")

# 使用说明
with st.expander("📖 使用说明"):
    st.markdown("""
    **Agent 工作台的工作流程：**

    1. **Research Agent（课题调研）**：分析研究课题，梳理研究方向、重难点，生成检索关键词
    2. **Paper Agent（文献检索）**：根据关键词搜索学术文献，整理文献清单
    3. **Writer Agent（论文撰写）**：根据文献资料，生成完整的论文大纲

    **注意事项：**
    - 每次运行约需 1-3 分钟，请耐心等待
    - 结果质量取决于课题描述的清晰程度
    - 建议使用具体、明确的研究课题
    """)
