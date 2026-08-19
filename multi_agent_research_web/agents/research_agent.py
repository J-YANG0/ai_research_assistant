"""
课题调研规划 Agent (Research Agent)
- 职责：输入研究主题 → 输出研究方向梳理、重难点分析、研究框架建议
- 基于 CrewAI 框架定义，对接硅基流动 MiMo 大模型
"""

# === 第三方库导入 ===
from crewai import Agent                # CrewAI 的核心类，用于定义一个智能体
import sys, os

# === 项目路径处理 ===
# 因为本文件在 agents/ 子目录下，直接运行时找不到上层的 config 模块
# 所以手动把项目根目录加入 Python 搜索路径
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

# === 从全局配置文件导入模型参数 ===
from config import LLM_MODEL_NAME, LLM_BASE_URL, MIMO_API_KEY
# 设置环境变量，让 CrewAI/LiteLLM 能找到小米 API
os.environ["OPENAI_API_KEY"] = MIMO_API_KEY
os.environ["OPENAI_API_BASE"] = LLM_BASE_URL



# ============================================================
# 工厂函数：创建 Research Agent 实例
# ============================================================

def create_research_agent(tools: list = None) -> Agent:
    """
    创建一个课题调研规划 Agent

    参数：
        tools: Agent 可调用的工具列表（如搜索、文献检索等）
               默认为空列表，后续在 agent_manager 中统一注入

    返回：
        CrewAI Agent 实例，可直接交给 Crew 执行任务

    工作流程：
        用户输入研究课题
        → Agent 梳理研究背景、提炼核心问题
        → 输出结构化调研报告（Markdown 格式）
    """

    return Agent(
        role="资深科研选题顾问",          # Agent 的角色名称，会出现在日志输出中
        goal="帮助用户分析研究课题...",    # Agent 要达成的最终目标
        backstory="你是一位在学术界...",  # Agent 的人设背景，影响回答风格和专业度
        tools=tools or [],               # Agent 可用工具列表，[] 表示暂不使用工具
        verbose=True,                    # 开启详细模式，打印 Agent 的思考过程（调试用）
        allow_delegation=False,          # 禁止将任务委派给其他 Agent（单 Agent 场景）
        llm=f"openai/{LLM_MODEL_NAME}", # 指定大模型，openai/ 前缀让 CrewAI 走 OpenAI 兼容接口
    )


# ============================================================
# 测试入口：直接运行此文件可验证 Agent 是否创建成功
# 命令：python agents/research_agent.py
# ============================================================

if __name__ == "__main__":
    # 调用工厂函数，创建 Agent 实例（注意必须加 ()）
    agent = create_research_agent()

    # 打印 Agent 基本信息，确认创建成功
    print(f"✅ Agent 创建成功: {agent.role}")
    print(f"📋 目标: {agent.goal}")
