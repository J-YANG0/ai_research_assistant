"""
RAG 知识库模块
- Chroma 向量数据库集成
- PDF 文档解析 → 分块 → 向量化 → 入库
- 基于文献的语义检索问答
"""

import os
import sys
from typing import List

# 项目路径处理
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from config import (
    CHROMA_PERSIST_DIR,
    EMBEDDING_MODEL,
    SILICONFLOW_API_KEY,
)
from core.llm import chat

# Embedding API 地址（硅基流动的 embedding 接口）
EMBEDDING_BASE_URL = "https://api.siliconflow.cn/v1"

def split_text(text: str, chunk_size: int = 500,overlap: int = 100) -> List[str]:
    """把长文本切成有重叠的小段
        - chunk_size:每段最多 500 字符
        - overlap:相邻两段重叠 100 字符（防止切断上下文）
    """
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = start + chunk_size - overlap
    return chunks

# --- 方案A：调用硅基流动 API（需要 API Key） ---
def get_embedding(text: str) -> List[float]:
    """调用硅基流动 API，把文本变成向量"""
    from openai import OpenAI
    client = OpenAI(
        api_key=SILICONFLOW_API_KEY,
        base_url=EMBEDDING_BASE_URL,
    )
    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=text,
    )
    return response.data[0].embedding

# # --- 方案B：本地 Embedding 模型（不需要 API Key） ---
# from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
#
# _embedding_fn = SentenceTransformerEmbeddingFunction(
#     model_name="paraphrase-multilingual-MiniLM-L12-v2"
# )
#
#
# def get_embedding(text: str) -> List[float]:
#     """用本地模型把文本变成向量（不调 API，不需要 Key）"""
#     return _embedding_fn([text])[0]


import chromadb

# 创建全局 Chroma 客户端，数据持久化到 data/chroma_db 目录
_chroma_client = chromadb.PersistentClient(path=CHROMA_PERSIST_DIR)

def get_or_create_collection(name: str = "literature"):
    """获取或创建一个 Chroma 集合（相当于数据库里的一张表）"""
    return _chroma_client.get_or_create_collection(
        name=name,
        metadata={"hnsw:space": "cosine"},  # 用余弦相似度衡量向量之间的距离
    )

def add_document(file_path: str, collection_name: str = "literature") -> str:
    """把 PDF 文档存入向量库"""
    from PyPDF2 import PdfReader

    # 1. 检查文件是否存在
    if not os.path.exists(file_path):
        return f"文件不存在: {file_path}"

    # 2. 提取 PDF 文字
    reader = PdfReader(file_path)
    full_text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            full_text += page_text + "\n"

    if not full_text.strip():
        return "PDF 无法提取文字，可能是扫描版"

    # 3. 分块
    chunks = split_text(full_text)
    file_name = os.path.basename(file_path)

    # 4. 获取集合
    collection = get_or_create_collection(collection_name)

    # 5. 逐块向量化并存入
    for i, chunk in enumerate(chunks):
        embedding = get_embedding(chunk)
        doc_id = f"{file_name}_chunk_{i}"
        collection.add(
            ids=[doc_id],
            embeddings=[embedding],
            documents=[chunk],
            metadatas=[{"source": file_name, "chunk_index": i}],
        )

    return f"文档「{file_name}」已入库，共 {len(chunks)} 个片段"


def rag_query(question: str, collection_name: str = "literature", top_k: int = 3) -> str:
    """RAG 检索问答：检索相关文献片段，让 LLM 基于文献回答"""

    # 1. 获取集合
    collection = get_or_create_collection(collection_name)

    # 2. 检查知识库是否为空
    if collection.count() == 0:
        return "知识库为空，请先上传文献。"

    # 3. 把问题变成向量
    question_embedding = get_embedding(question)

    # 4. 在 Chroma 中找最相似的 top_k 个片段
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=min(top_k, collection.count()),
    )

    # 5. 取出检索到的文字和来源
    retrieved_docs = results["documents"][0]
    sources = [m["source"] for m in results["metadatas"][0]]

    # 6. 拼接成上下文
    context = "\n\n---\n\n".join(retrieved_docs)
    source_info = "、".join(set(sources))

    # 7. 让 LLM 基于文献内容回答
    system_prompt = (
        "你是一个学术研究助手。请根据以下文献内容回答用户的问题。\n"
        "1. 只基于提供的文献内容回答，不要编造\n"
        "2. 如果文献中没有相关信息，请如实说明\n"
        "3. 回答末尾注明引用来源"
    )

    user_message = (
        f"## 文献内容\n{context}\n\n"
        f"## 用户问题\n{question}\n\n"
        f"请基于上述文献回答问题，并注明引用来源：「{source_info}」"
    )

    # 8. 调用 LLM 生成回答
    answer = chat(user_message, system_prompt=system_prompt)
    return answer


if __name__ == "__main__":
    print("=" * 50)
    print("RAG 知识库测试")
    print("=" * 50)

    # 测试 1：Embedding API 能不能用
    print("\n测试 Embedding API...")
    try:
        vec = get_embedding("大语言模型在教育领域的应用")
        print(f"Embedding 成功，向量维度: {len(vec)}")
    except Exception as e:
        print(f"Embedding 失败: {e}")

    # 测试 2：Chroma 能不能用
    print("\n测试 Chroma 向量库...")
    col = get_or_create_collection("test")
    print(f"Collection 创建成功，当前文档数: {col.count()}")










