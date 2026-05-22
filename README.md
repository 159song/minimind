# MiniMind

基于 **Qwen3.5-0.8B** 的极简 LLM 训练框架，覆盖 Pretrain、SFT、LoRA、DPO、PPO、GRPO、Agent RL、知识蒸馏等完整训练链路。所有核心算法均使用 PyTorch 原生实现，不依赖第三方高层抽象接口。

训练脚本通过 `--hf_model_path` 统一加载任意 HuggingFace 格式模型，兼容 `transformers`、`llama.cpp`、`vllm`、`ollama` 等主流生态。

---

## 项目架构

### 目录结构

```
minimind/
├── model/                        # 模型定义（参考实现 + tokenizer）
│   ├── model_minimind.py         # 从零实现的 64M Transformer (Dense + MoE)
│   ├── model_lora.py             # LoRA 低秩适配器
│   ├── tokenizer.json            # BPE 分词器 (vocab_size=6400)
│   └── tokenizer_config.json     # 分词器配置
├── dataset/                      # 数据和数据集加载
│   ├── lm_dataset.py             # 各类 Dataset 定义
│   ├── menu.jsonl                # 点餐场景训练数据
│   ├── tools_defination.py       # Agent RL 工具定义 (35+ 工具)
│   ├── tools_excaute.py          # 模拟工具执行
│   └── tools_test_case.py        # 工具调用评测用例
├── trainer/                      # 训练脚本
│   ├── train_pretrain.py         # 预训练
│   ├── train_full_sft.py         # 全参监督微调
│   ├── train_lora.py             # LoRA 高效微调
│   ├── train_distillation.py     # 知识蒸馏
│   ├── train_dpo.py              # DPO 偏好对齐
│   ├── train_grpo.py             # GRPO/CISPO 强化学习
│   ├── train_ppo.py              # PPO 强化学习 (Actor-Critic)
│   ├── train_agent.py            # Agent RL (工具调用+在线RL)
│   ├── train_tokenizer.py        # BPE 分词器训练 (参考用)
│   ├── trainer_utils.py          # 训练公共工具
│   └── rollout_engine.py         # 可插拔 Rollout 引擎 (Torch/SGLang)
├── scripts/                      # 部署和工具脚本
│   ├── serve_openai_api.py       # OpenAI 兼容 API 服务端
│   ├── web_demo.py               # Streamlit WebUI
│   ├── chat_api.py               # Ollama API 客户端
│   ├── convert_model.py          # 模型格式转换
│   ├── eval_toolcall.py          # 工具调用评测
│   └── test_vllm.py              # vLLM 推理测试
├── eval_llm.py                   # 命令行推理/对话
├── out/                          # 训练产出 .pth 权重
├── checkpoints/                  # 训练断点续训目录
└── requirements.txt              # Python 依赖
```

### 基座模型

默认基座模型为 **Qwen3.5-0.8B**（`Qwen/Qwen3.5-0.8B`），约 0.8B 参数量，可通过 `--hf_model_path` 替换为任意 HuggingFace 模型。

`model/model_minimind.py` 是从零实现的 64M 参考模型（Dense + MoE），保留了完整的模型架构代码供学习参考，但训练脚本不再直接依赖它——所有训练统一通过 `AutoModelForCausalLM.from_pretrained()` 加载。

### 训练链路

每个阶段通过 `--hf_model_path` 加载上一阶段的模型：

```
下载基座模型              → Qwen3.5-0.8B (或任意 HuggingFace 模型)
        ↓
train_pretrain.py       → 预训练 / 继续预训练 (纯文本 next-token 预测)
        ↓
train_full_sft.py       → 全参 SFT (指令微调，仅对 assistant 回复计算 loss)
  或 train_lora.py      → LoRA 高效微调 (冻结基座，仅训练低秩适配器)
        ↓
train_distillation.py   → 知识蒸馏 (教师→学生，CE + KL loss)
        ↓
train_dpo.py            → DPO 偏好对齐 (从 chosen/rejected 对直接优化策略)
  或 train_grpo.py      → GRPO/CISPO (分组归一化优势，无需 critic)
  或 train_ppo.py       → PPO (Actor-Critic + GAE，需要 critic 模型)
        ↓
train_agent.py          → Agent RL (多轮工具调用 + 在线 RL)
```

数据集格式：

| 阶段 | 数据集类 | 数据文件 | 格式说明 |
|------|---------|---------|---------|
| Pretrain | `PretrainDataset` | `pretrain_t2t.jsonl` | 纯文本 text-to-text |
| SFT/LoRA | `SFTDataset` | `sft_t2t.jsonl` | 多轮对话，含 system/user/assistant |
| DPO | `DPODataset` | `dpo.jsonl` | chosen/rejected 偏好对 |
| GRPO/PPO | `RLAIFDataset` | `rlaif.jsonl` | 含 prompt + 空 assistant 占位 |
| Agent RL | `AgentRLDataset` | `agent_rl.jsonl` | 含 messages + tools + gt |

---

## 使用文档

### 环境配置

```bash
pip install -r requirements.txt
# 核心依赖: torch, transformers>=4.57.6, trl, datasets, swanlab, streamlit, fastapi
```

硬件要求：

| 训练阶段 | 最低显存 | 推荐显卡 |
|---------|---------|---------|
| Pretrain / SFT / LoRA | 4 GB | RTX 3060+ |
| DPO | 6 GB | RTX 3060 Ti+ |
| GRPO / PPO / Agent RL | 10 GB | RTX 3090 / 4090 |
| 蒸馏 | 8 GB | RTX 3070+ |

### 快速开始：下载模型并推理

```bash
# 从 HuggingFace 下载基座模型
huggingface-cli download Qwen/Qwen3.5-0.8B --local-dir ../Qwen3.5-0.8B
```

命令行推理：

```bash
# 交互对话
python eval_llm.py --model_path ../Qwen3.5-0.8B

# 更多参数
python eval_llm.py \
  --model_path ../Qwen3.5-0.8B \
  --temperature 0.85 \
  --top_p 0.95 \
  --max_new_tokens 8192 \
  --historys 4          # 携带前 4 轮历史对话
```

### 启动 API 服务

```bash
python scripts/serve_openai_api.py --model_path ../Qwen3.5-0.8B --port 8000
```

客户端调用：

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="none")

response = client.chat.completions.create(
    model="minimind",
    messages=[{"role": "user", "content": "你好"}],
    temperature=0.7,
    stream=True
)
for chunk in response:
    print(chunk.choices[0].delta.content or "", end="")

# 工具调用（需 Agent 模型）
response = client.chat.completions.create(
    model="minimind-agent",
    messages=[{"role": "user", "content": "今天北京天气怎么样？"}],
    tools=[{"type": "function", "function": {
        "name": "get_current_weather", "description": "获取天气",
        "parameters": {"location": "city name"}
    }}]
)

# 开启思考模式
response = client.chat.completions.create(
    model="minimind",
    messages=[{"role": "user", "content": "解方程 x^2 + 5x + 6 = 0"}],
    extra_body={"open_thinking": True}
)
```

API 支持：`streaming` 流式输出、`reasoning_content` / `<think>` 标签解析、`tool_calls` / `<tool_call>` 标签解析、`open_thinking` 自适应思考。

### 启动 WebUI

```bash
streamlit run scripts/web_demo.py --server.port 8501
```

功能：多模型切换、思考开关、工具选择（天气/计算器/翻译/汇率/时间/单位换算）、多轮对话、中英文界面。

### 训练命令

所有训练脚本统一接口：
- `--hf_model_path`：HuggingFace 格式模型路径（默认 `../Qwen3.5-0.8B`，可不传）
- `--from_resume 1`：自动检测并续训
- `--use_wandb`：启用 SwanLab 训练可视化
- `--use_compile 1`：启用 `torch.compile` 加速
- 自动支持单机多卡 DDP（检测 `RANK` 环境变量）

#### 1. 预训练

```bash
python trainer/train_pretrain.py \
  --hf_model_path ../Qwen3.5-0.8B \
  --data_path ../dataset/pretrain_t2t_mini.jsonl \
  --epochs 2 \
  --batch_size 32 \
  --learning_rate 5e-4 \
  --accumulation_steps 8 \
  --max_seq_len 340 \
  --save_interval 1000 \
  --save_weight pretrain \
  --use_wandb
```

#### 2. 全参 SFT

```bash
python trainer/train_full_sft.py \
  --hf_model_path ../Qwen3.5-0.8B \
  --data_path ../dataset/sft_t2t_mini.jsonl \
  --epochs 2 \
  --batch_size 16 \
  --learning_rate 1e-5 \
  --max_seq_len 768 \
  --save_weight full_sft \
  --use_wandb
```

#### 3. LoRA 高效微调

```bash
python trainer/train_lora.py \
  --hf_model_path ../Qwen3.5-0.8B \
  --data_path ../dataset/lora_medical.jsonl \
  --lora_name lora_medical \
  --epochs 10 \
  --batch_size 32 \
  --learning_rate 1e-4 \
  --use_wandb

# 合并 LoRA 权重
python scripts/convert_model.py --merge_lora \
  --base_path ../Qwen3.5-0.8B \
  --lora_path ../out/lora_medical_Qwen3.5-0.8B.pth \
  --output_path ../out/merged_Qwen3.5-0.8B.pth
```

#### 4. 知识蒸馏

```bash
python trainer/train_distillation.py \
  --hf_student_path ../Qwen3.5-0.8B \
  --hf_teacher_path ../out/full_sft_Qwen3.5-0.8B.pth \
  --data_path ../dataset/sft_t2t_mini.jsonl \
  --epochs 6 \
  --batch_size 32 \
  --learning_rate 5e-6 \
  --alpha 0.5 \
  --temperature 1.5 \
  --save_weight dllm
```

#### 5. DPO 偏好对齐

```bash
python trainer/train_dpo.py \
  --hf_model_path ../out/full_sft_Qwen3.5-0.8B.pth \
  --data_path ../dataset/dpo.jsonl \
  --epochs 1 \
  --batch_size 8 \
  --learning_rate 4e-8 \
  --beta 0.15 \
  --max_seq_len 1024 \
  --save_weight dpo
```

#### 6. GRPO / CISPO 强化学习

```bash
python trainer/train_grpo.py \
  --hf_model_path ../out/full_sft_Qwen3.5-0.8B.pth \
  --data_path ../dataset/rlaif.jsonl \
  --epochs 1 \
  --batch_size 2 \
  --learning_rate 3e-7 \
  --num_generations 6 \
  --beta 0.1 \
  --loss_type cispo \
  --epsilon 0.2 \
  --epsilon_high 5.0 \
  --reward_model_path ../../internlm2-1_8b-reward \
  --thinking_ratio 0.9 \
  --save_weight grpo

# 使用 SGLang 加速 rollout
python trainer/train_grpo.py \
  --hf_model_path ../out/full_sft_Qwen3.5-0.8B.pth \
  --rollout_engine sglang \
  --sglang_base_url http://localhost:8998 \
  ... # 其他参数同上
```

#### 7. PPO 强化学习 (Actor-Critic)

```bash
python trainer/train_ppo.py \
  --hf_model_path ../out/full_sft_Qwen3.5-0.8B.pth \
  --data_path ../dataset/rlaif.jsonl \
  --epochs 1 \
  --batch_size 2 \
  --learning_rate 3e-7 \
  --critic_learning_rate 5e-7 \
  --clip_epsilon 0.2 \
  --kl_coef 0.02 \
  --gamma 1.0 \
  --lam 0.95 \
  --ppo_update_iters 2 \
  --mini_batch_size 2 \
  --save_weight ppo_actor
```

#### 8. Agent RL (工具调用强化学习)

```bash
python trainer/train_agent.py \
  --hf_model_path ../out/full_sft_Qwen3.5-0.8B.pth \
  --data_path ../dataset/agent_rl.jsonl \
  --epochs 1 \
  --batch_size 2 \
  --learning_rate 3e-7 \
  --num_generations 4 \
  --beta 0.1 \
  --loss_type cispo \
  --max_seq_len 1024 \
  --max_gen_len 768 \
  --max_total_len 2500 \
  --thinking_ratio 0.1 \
  --reward_model_path ../../internlm2-1_8b-reward \
  --save_weight agent
```

### 模型转换

```bash
# .pth 权重 → HuggingFace Transformers 格式
python scripts/convert_model.py --from_torch \
  --input_path ../out/full_sft_Qwen3.5-0.8B.pth \
  --output_path ../Qwen3.5-0.8B-sft

# .pth 权重 → Qwen3 格式 (兼容 llama.cpp/vLLM)
python scripts/convert_model.py --from_torch_to_qwen \
  --input_path ../out/full_sft_Qwen3.5-0.8B.pth \
  --output_path ../Qwen3.5-0.8B-qwen-format
```

### 工具调用评测

```bash
# 本地模型评测（覆盖 30+ 场景：天气/计算/换算/汇率/翻译/时间等）
python scripts/eval_toolcall.py --model_path ../out/agent_Qwen3.5-0.8B.pth --backend local

# 通过 OpenAI API 评测
python scripts/eval_toolcall.py --model_path ../out/agent_Qwen3.5-0.8B.pth --backend api --base_url http://localhost:8000/v1
```

---

## 许可证

Apache License 2.0
