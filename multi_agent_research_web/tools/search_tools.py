"""
联网搜索工具
- 为 Agent 提供网络搜索能力
- 使用 Semantic Scholar API（国内可访问，免费无需 Key）
"""

import requests
import time
from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class SearchInput(BaseModel):
    """搜索工具输入参数"""
    query: str = Field(description="搜索关键词，如 'LLM education application' ")


class ScholarSearchTool(BaseTool):
    """学术文献搜索工具（Semantic Scholar）"""
    name: str = "search_scholar"
    description: str = "搜索学术文献，输入关键词，返回论文列表"
    args_schema: type[BaseModel] = SearchInput

    def _run(self, query: str) -> str:
        """执行搜索（使用 Semantic Scholar API，带重试机制）"""
        import time
        try:
            url = "https://api.semanticscholar.org/graph/v1/paper/search"
            params = {
                "query": query,
                "limit": 5,
                "fields": "title,authors,year,abstract,url",
            }

            # 带重试的请求（处理 429 频率限制）
            for attempt in range(3):
                resp = requests.get(url, params=params, timeout=30)
                if resp.status_code == 429:
                    time.sleep(5)  # 等 5 秒后重试
                    continue
                resp.raise_for_status()
                break
            else:
                return "搜索 API 频率限制，请稍后再试。"
            data = resp.json()

            papers = data.get("data", [])
            if not papers:
                return "未找到相关论文，请尝试换一组关键词。"

            results = []
            for i, paper in enumerate(papers, 1):
                title = paper.get("title", "未知标题")
                year = paper.get("year", "未知年份")
                authors = [a.get("name", "") for a in (paper.get("authors") or [])[:3]]
                abstract = (paper.get("abstract") or "无摘要")[:200]
                paper_url = paper.get("url", "")

                results.append(
                    f"[{i}] {title}\n"
                    f"    作者: {', '.join(authors)}\n"
                    f"    年份: {year}\n"
                    f"    摘要: {abstract}...\n"
                    f"    链接: {paper_url}\n"
                )
            return "\n".join(results)

        except Exception as e:
            return f"搜索出错: {e}"


# 创建工具实例
search_tool = ScholarSearchTool()

# 测试入口
if __name__ == "__main__":
    print("测试学术搜索工具（Semantic Scholar）...\n")
    result = search_tool.run("large language model education")
    print(result)