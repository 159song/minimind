"""Test script for vLLM minimind server."""

import json
from openai import OpenAI

# /home/zxs/miniconda3/envs/minimind/bin/vllm serve \
#     /home/zxs/DeepLearning/personal_project/minimind/minimind-3 \
#     --served-model-name "minimind" \
#     --host 0.0.0.0 --port 8000 \
#     --gpu-memory-utilization 0.4 \
#     --max-model-len 4096
client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed")


def test_models():
    """List available models."""
    models = client.models.list()
    print(f"[models] {len(models.data)} model(s): {[m.id for m in models.data]}")


def test_chat_single():
    """Single-turn chat completion."""
    resp = client.chat.completions.create(
        model="minimind",
        messages=[{"role": "user", "content": "你好，用一句话介绍自己"}],
        max_tokens=64,
    )
    content = resp.choices[0].message.content
    usage = resp.usage
    print(
        f"[chat/single] tokens: {usage.prompt_tokens}→{usage.completion_tokens}, reply: {content}"
    )


def test_chat_multi():
    """Multi-turn chat completion."""
    resp = client.chat.completions.create(
        model="minimind",
        messages=[
            {"role": "user", "content": "什么是机器学习？"},
            {
                "role": "assistant",
                "content": "机器学习是人工智能的一个分支，让计算机从数据中学习规律。",
            },
            {"role": "user", "content": "再简单一点解释"},
        ],
        max_tokens=128,
    )
    print(f"[chat/multi]  reply: {resp.choices[0].message.content}")


def test_chat_stream():
    """Streaming chat completion."""
    print("[chat/stream]", end=" ", flush=True)
    stream = client.chat.completions.create(
        model="minimind",
        messages=[{"role": "user", "content": "用一句话解释什么是深度学习"}],
        max_tokens=64,
        stream=True,
    )
    tokens = []
    for chunk in stream:
        delta = chunk.choices[0].delta
        if delta.content:
            tokens.append(delta.content)
    print("".join(tokens))


if __name__ == "__main__":
    print("Testing vLLM minimind server on http://localhost:8000\n")
    test_models()
    print()
    test_chat_single()
    print()
    test_chat_multi()
    print()
    test_chat_stream()
    print("\nDone.")
