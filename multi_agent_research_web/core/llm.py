"""
    LLM客户端封装
    - 统一管理大模型调用逻辑
    - 封装 Open AI SDK 调用 MiMo v2.5pro
    - 提供同步/异步调用接口
"""

from openai import OpenAI
import os
import sys

# 把项目根目录加入 Python 路径，确保能导入 config
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from config import (
    MIMO_API_KEY,
    LLM_MODEL_NAME,
    LLM_BASE_URL,
    LLM_TEMPERATURE,
    LLM_MAX_TOKENS,
)

def get_llm_client() -> OpenAI:
    """
    获取OpenAI 客户端实例
    返回的client 可以直接调用 chat.completions.create()
    """
    if not MIMO_API_KEY:
        raise ValueError(
            "未配置 MIMO_API_KEY！\n"
            "请在 .env 文件中填入小米 MiMo API_KEY"
        )
    client = OpenAI(
        api_key=MIMO_API_KEY,
        base_url=LLM_BASE_URL,
    )
    return client

def chat(user_message: str,system_prompt: str = "你是一个有用的AI助手。") -> str:
    """
    单论对话调用(最基本的调用方式)
    参数：
        use_message:用户输入的消息
        system_prompt:系统提示词，定义 AI 的角色和行为
    返回：
        AI 生成的文本回复
    """
    client = get_llm_client()
    response = client.chat.completions.create(
        model = LLM_MODEL_NAME,
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ],
        temperature = LLM_TEMPERATURE,
        max_tokens = LLM_MAX_TOKENS,
    )

    return response.choices[0].message.content

def chat_with_history(message:list[dict]) -> str:
    """
    多轮对话调用（支持上下文记忆）
    参数:
        messages: 消息列表，格式为 [{"role": "user", "content": "..."}, ...]
    返回:
        AI 生成的文本回复
    """
    client = get_llm_client()
    response = client.chat.completions.create(
        model = LLM_MODEL_NAME,
        messages = message,
        temperature = LLM_TEMPERATURE,
        max_tokens = LLM_MAX_TOKENS,
    )
    return response.choices[0].message.content

# ============================================================
# 测试入口：直接运行此文件可以验证 LLM 连通性
# 命令: python core/llm.py
# ============================================================

if __name__ == "__main__":
    print("=" * 50)
    print("🧪 LLM 连通性测试")
    print(f"📍 模型: {LLM_MODEL_NAME}")
    print(f"📍 API 地址: {LLM_BASE_URL}")
    print("=" * 50)
    try:
        reply = chat("你好，请用一句话介绍你自己。")
        print(f"\n✅ 模型回复: {reply}")
        print("\n🎉 LLM 客户端连接成功！")
    except Exception as e:
        print(f"\n❌ 连接失败: {e}")
        print("\n请检查:")
        print("  1. .env 文件中是否填了正确的 SILICONFLOW_API_KEY")
        print("  2. 网络是否能访问 api.siliconflow.cn")


