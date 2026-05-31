from __future__ import annotations

import os

import httpx
from dotenv import load_dotenv

from .schemas import Source

load_dotenv()


async def generate_with_llm(question: str, sources: list[Source]) -> str | None:
    api_key = os.getenv("AI_API_KEY")
    base_url = os.getenv("AI_BASE_URL", "https://api.deepseek.com")
    model = os.getenv("AI_MODEL", "deepseek-chat")

    if not api_key or not sources:
        return None

    context = "\n\n".join(
        f"[{index + 1}] 来源：{source.title}\n{source.snippet}"
        for index, source in enumerate(sources)
    )
    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "你是校园知识库 AI 助手。只能基于给定资料回答，"
                    "如果资料不足，要明确说明无法确认。回答要简洁，并提醒用户查看引用来源。"
                ),
            },
            {
                "role": "user",
                "content": f"问题：{question}\n\n知识库片段：\n{context}",
            },
        ],
        "temperature": 0.2,
    }

    try:
        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.post(
                f"{base_url.rstrip('/')}/chat/completions",
                headers={"Authorization": f"Bearer {api_key}"},
                json=payload,
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"].strip()
    except (httpx.HTTPError, KeyError, IndexError):
        return None
