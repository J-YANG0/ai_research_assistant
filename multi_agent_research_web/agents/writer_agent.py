"""
WriterAgent — 论文撰写助手
职责：根据研究资料生成论文大纲、引言、摘要等章节
"""

from crewai import Agent
import sys, os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from config import LLM_MODEL_NAME, LLM_BASE_URL, MIMO_API_KEY
# 设置环境变量，让 CrewAI/LiteLLM 能找到小米 API
os.environ["OPENAI_API_KEY"] = MIMO_API_KEY
os.environ["OPENAI_API_BASE"] = LLM_BASE_URL


def create_writer_agent(tools: list = None) -> Agent:
    return Agent(
        role="资深学术论文撰写专家",
        goal="根据研究资料撰写结构清晰、逻辑严谨、符合学术规范的论文大纲和章节初稿",
        backstory=(
            "你是一位在顶级期刊发表过数十篇论文的学术写作专家。"
            "你精通学术论文的写作规范和结构要求，"
            "擅长将复杂的研究内容转化为清晰易懂的学术语言。"
            "你特别注重论文的逻辑连贯性、论证严密性和格式规范性。"
            "你了解不同学科领域的写作惯例，能够根据目标期刊调整写作风格。"
        ),
        tools=tools or [],
        verbose=True,
        allow_delegation=False,
        llm=f"openai/{LLM_MODEL_NAME}",
    )


if __name__ == "__main__":
    agent = create_writer_agent()
    print(f"✅ Agent 创建成功: {agent.role}")
    print(f"📋 目标: {agent.goal}")
