"""
文献解析工具
- 解析上传的 PDF 文件
- 提取文本内容供 Agent 分析
"""

import os
from crewai.tools import BaseTool  # CrewAI 工具基类
from pydantic import BaseModel, Field  # 数据模型验证
from typing import Type


class PDFInput(BaseModel):
    """PDF解析工具的输入参数"""
    file_path: str = Field(description="PDF文件的路径，如 data/论文.pdf")


class PDFParseTool(BaseTool):
    """PDF 文献解析工具"""

    # 工具名称，Agent 看到的名字
    name: str = "PDF文献解析"
    # 工具描述，Agent 根据这个决定什么时候用
    description: str = "解析PDF文件，提取文本内容，输入文件路径"
    # 绑定输入参数格式
    args_schema: Type[BaseModel] = PDFInput

    def _run(self, file_path: str) -> str:
        """解析PDF，提取文本内容"""
        try:
            # 1. 检查文件是否存在
            if not os.path.exists(file_path):
                return f"文件不存在: {file_path}"

            # 2. 用 PyPDF2 读取 PDF
            from PyPDF2 import PdfReader
            reader = PdfReader(file_path)

            # 3. 逐页提取文字
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"

            # 4. 检查是否提取到内容
            if not text.strip():
                return "PDF文件无法提取文字，可能是扫描版PDF。"

            # 5. 返回前3000字，避免太长超出模型限制
            return text[:3000] if len(text) > 3000 else text

        except Exception as e:
            return f"解析PDF出错: {e}"


# 创建工具实例
pdf_tool = PDFParseTool()

# 测试入口
if __name__ == "__main__":
    print("📄 测试PDF解析工具...\n")
    # 用一个测试路径（需要你放一个真实PDF到 data/ 下才能测试）
    test_path = os.path.join(os.path.dirname(__file__), "..", "data", "test.pdf")
    if os.path.exists(test_path):
        result = pdf_tool.run(test_path)
        print(result)
    else:
        print(f"测试文件不存在: {test_path}")
        print("请放一个PDF文件到 data/ 文件夹下，重命名为 test.pdf 后重新测试。")
