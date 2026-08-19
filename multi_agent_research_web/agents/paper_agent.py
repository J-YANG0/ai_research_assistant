"""
PaperAgent — 文献检索员
职责：根据关键词搜索学术论文、整理文献摘要和元数据
"""

from crewai import Agent
import sys, os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from config import LLM_MODEL_NAME, LLM_BASE_URL, MIMO_API_KEY
# 设置环境变量，让 CrewAI/LiteLLM 能找到小米 API
os.environ["OPENAI_API_KEY"] = MIMO_API_KEY
os.environ["OPENAI_API_BASE"] = LLM_BASE_URL



def create_paper_agent(tools: list = None) -> Agent:
    return Agent(
        role="专业文献检索员",
        goal="高效检索与课题相关的高质量学术文献，整理文献摘要、作者、年份等关键信息",
        backstory=(
            "你是一位经验丰富的学术图书馆员，精通各种学术数据库的检索技巧。"
            "你擅长用精准的关键词组合找到最相关的文献，"
            "能够快速判断文献的质量和相关性，"
            "并以结构化的方式整理出文献清单，包括标题、作者、年份、摘要和DOI。"
            "你特别擅长发现那些容易被忽略但非常重要的经典文献。"
        ),
        tools=tools or [],
        verbose=True,
        allow_delegation=False,
        llm=f"openai/{LLM_MODEL_NAME}",
    )


if __name__ == "__main__":
    agent = create_paper_agent()
    print(f"✅ Agent 创建成功: {agent.role}")
    print(f"📋 目标: {agent.goal}")
