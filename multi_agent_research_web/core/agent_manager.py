"""
Agent 调度中心
- 组装 Agent、Tool、Task
- 用 CrewAI Crew 编排任务流水线
"""

import sys
import os
import io

# 解决 Windows 控制台 GBK 编码问题（CrewAI 输出 emoji 会报错）
os.environ["PYTHONIOENCODING"] = "utf-8"
# 强制 stdout/stderr 使用 UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from crewai import Crew, Task, Process
from agents.research_agent import create_research_agent
from agents.paper_agent import create_paper_agent
from agents.writer_agent import create_writer_agent
from tools.search_tools import search_tool

def run_crewai_pipeline(topic: str) -> str:
    """
    执行完整的研究流水线
    输入课题 → 输出研究计划 + 文献 + 论文大纲
    """

    # 1. 创建三个 Agent，给文献检索员装上搜索工具
    research_agent = create_research_agent()
    paper_agent = create_paper_agent(tools=[search_tool])
    writer_agent = create_writer_agent()

    # 2. 定义三个 Task
    task_research = Task(
        description=f"分析研究课题「{topic}」，生成5个检索关键词和研究计划",
        expected_output="检索关键词列表 + 分阶段研究计划",
        agent=research_agent,
    )

    task_paper = Task(
        description="用上面的关键词搜索学术文献，整理5篇最相关的论文",
        expected_output="结构化的文献列表，包含标题、作者、年份、摘要和链接",
        agent=paper_agent,
    )

    task_write = Task(
        description="根据文献资料，生成一份完整的论文大纲",
        expected_output="完整的论文大纲，包含引言、文献综述、方法、预期结果等章节",
        agent=writer_agent,
    )

    # 3. 组建 Crew，按顺序执行
    crew = Crew(
        agents=[research_agent, paper_agent, writer_agent],
        tasks=[task_research, task_paper, task_write],
        process=Process.sequential,
        verbose=False,  # 关闭详细输出，避免 Windows GBK 编码报错
    )

    # 4. 启动！
    result = crew.kickoff()
    return result


if __name__ == "__main__":
    print("🚀 启动 AI 科研助理...\n")
    topic = "大语言模型在教育领域的应用研究"
    print(f"📋 研究课题: {topic}\n")
    print("=" * 50)
    result = run_crewai_pipeline(topic)
    print("\n" + "=" * 50)
    print("📄 最终结果:\n")
    print(result)