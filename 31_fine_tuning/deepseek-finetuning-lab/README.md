# DeepSeek Fine-Tuning Lab: Python Mentor (QLoRA)

Fine-tuning [`deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B) with **QLoRA** to build a small **Python programming mentor**, trained on a 1.5B-parameter model with a free-tier Google Colab T4 GPU.

**Published adapter:** [`Shehzee/python-mentor-qlora`](https://huggingface.co/Shehzee/python-mentor-qlora) on the Hugging Face Hub

> **Project status: educational experiment, not a production model.**
> In a small manual evaluation of 10 Python questions, the adapter answered **3 correctly, 3 partially correctly and 4 incorrectly** (average 2.80 / 5). One of the incorrect answers was to the question *"What is a variable in Python?"*, which appears verbatim in the training data. Read [Limitations](#limitations) before relying on any output.

---

## Table of Contents

1. [Objective](#objective)
2. [What Is Published: a PEFT LoRA Adapter](#what-is-published-a-peft-lora-adapter)
3. [Repository Structure](#repository-structure)
4. [Architecture](#architecture)
5. [Dataset Preparation](#dataset-preparation)
6. [QLoRA and LoRA Configuration](#qlora-and-lora-configuration)
7. [Training](#training)
8. [Results](#results)
9. [Inference Workflow](#inference-workflow)
10. [Installation](#installation)
11. [Usage](#usage)
12. [Reproducing the Training Run](#reproducing-the-training-run)
13. [Limitations](#limitations)
14. [What Was Not Done](#what-was-not-done)
15. [Environment Used for Training](#environment-used-for-training)
16. [License and Attribution](#license-and-attribution)
17. [Open TODOs](#open-todos)

---

## Objective

The goal is to adapt a small reasoning-distilled language model toward a concise Python tutor (the dataset covers explaining concepts, walking through code, predicting output and debugging), **and to document the full fine-tuning workflow honestly**: data validation, 4-bit loading, LoRA adapter setup, training, evaluation, export and publishing.

The project is a learning exercise in practical fine-tuning under limited compute. It does not aim for state-of-the-art accuracy and makes no benchmark claims. How far the adapter actually gets toward the goal is shown in [Results](#results).

---

## What Is Published: a PEFT LoRA Adapter

The artifact on the Hugging Face Hub is a **PEFT LoRA adapter, not a standalone model**. It contains the trained low-rank adapter weights (`adapter_model.safetensors`, listed as 73.9 MB on the Hub) plus tokenizer and configuration files (85.4 MB for the whole Hub repository, as listed when this README was reviewed). It does **not** contain the DeepSeek base weights.

To use it you must load the **compatible base model**, `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, and attach the adapter to it (see [Usage](#usage)). The adapter was trained against this specific base model; use with any other base model is unsupported and untested.

| Item | Value |
|---|---|
| Hub repository | https://huggingface.co/Shehzee/python-mentor-qlora (the model card in `python_mentor_qlora_adapter/README.md` and the code below use this same ID) |
| Hub license metadata | `mit` (see [License and Attribution](#license-and-attribution) for the adapter vs base-model distinction) |
| Artifact type | PEFT LoRA adapter (`adapter_model.safetensors`) |
| Required base model | `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` |
| Trainable adapter parameters | 18,464,768 (1.0284% of 1,795,552,768 total, as reported by PEFT) |
| Adapter model card | [`python_mentor_qlora_adapter/README.md`](python_mentor_qlora_adapter/README.md) (kept separate from this file) |

Files produced by the notebook's export step (listed in the notebook output), all present in the Hub repository: `adapter_model.safetensors`, `adapter_config.json`, `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`, `training_args.bin` and `README.md` (the Hub adds `.gitattributes`).

The notebook's integrity check printed `Archive size: 67.25 MB` for the ZIP of these files. The notebook divides bytes by 1024², so that figure is MiB, and it is the *compressed* archive size. The ZIP was deleted in the notebook's cleanup step and cannot be re-checked, so the Hub file sizes above are the figures to rely on.

Publishing an adapter on the Hub only stores the files. It does not create a hosted inference API.

---

## Repository Structure

```text
deepseek-finetuning-lab/
├── .venv/                                      # local virtual environment
├── data/
│   └── dataset.jsonl                           # training dataset (see Open TODOs)
├── notebooks/
│   └── python_mentor_qlora_finetuning.ipynb    # end-to-end training notebook (Google Colab)
├── python_mentor_qlora_adapter/                # exported LoRA adapter + its own model card
│   ├── README.md                               # adapter model card (separate from this file)
│   ├── adapter_config.json
│   ├── adapter_model.safetensors
│   ├── chat_template.jinja
│   ├── tokenizer.json
│   ├── tokenizer_config.json
│   └── training_args.bin
├── src/                                        # TODO: contents not inspected, document them here
├── .python-version                             # Python version pin for the local environment
├── pyproject.toml                              # project metadata and dependencies (uv)
├── uv.lock                                     # locked dependency versions (uv)
└── README.md                                   # this file
```

The notebook is the source of truth for every number in this README. TODO: in VS Code, `dataset.jsonl`, `adapter_model.safetensors` and `training_args.bin` appear greyed out, which usually means Git-ignored. Confirm which files are actually committed to GitHub and adjust the links in this README if the dataset or adapter weights are not published here (the weights are on the Hugging Face Hub).

---

## Architecture

The base model stays frozen and is held in 4-bit precision while training. Only small LoRA matrices attached to the attention and feed-forward projections receive gradient updates. The result is saved as an adapter that is later re-attached to the base model.

```mermaid
flowchart LR
    subgraph DATA["Training data"]
        D["1,509 single-turn Python Q&A examples<br/>1,261 train / 248 evaluation"]
    end
    subgraph BASE["Frozen base model"]
        B["DeepSeek-R1-Distill-Qwen-1.5B<br/>4-bit NF4, double quantization, FP16 compute"]
    end
    subgraph LORA["Trainable LoRA adapters"]
        L["r=16, alpha=32, dropout=0.05<br/>7 projection types in each of 28 layers"]
    end
    D --> T["Hugging Face Trainer<br/>loss on assistant answer tokens only"]
    B --> T
    L -->|"attached to"| B
    T --> A["PEFT LoRA adapter<br/>Shehzee/python-mentor-qlora"]
    A -.->|"requires at inference"| B
```

The base architecture is `Qwen2ForCausalLM` with 28 decoder layers, hidden size 1536, and `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` and `down_proj` linear layers in each block (from the model summary printed in the notebook).

---

## Dataset Preparation

### Format

The dataset is a JSONL file in which each record has the fields `id`, `category`, `difficulty`, `messages` and `split`. `messages` holds exactly one `user` message followed by one `assistant` message (single-turn). The `split` field assigns each record to `train` or `evaluation`; the notebook uses it as given. The notebook uploads the file in Colab as `dataset.jsonl`.

### Validation and cleaning

```mermaid
flowchart TD
    A["dataset.jsonl<br/>1,510 records"] --> B["Structure validation<br/>roles, non-empty content"]
    B --> C["1 malformed record removed<br/>PYM-000757"]
    C --> D["1,509 records"]
    D --> E["Metadata checks<br/>category, difficulty, split, IDs, missing values"]
    E --> F["Token-length analysis<br/>max 357, none above 512"]
    F --> G["Split by the split column"]
    G --> H["1,261 training examples"]
    G --> I["248 evaluation examples"]
    H --> J["Chat-template tokenization<br/>prompt tokens masked with -100"]
    I --> J
```

| Check | Result (from the notebook) |
|---|---|
| Initial records | 1,510 |
| Removed | 1 (`PYM-000757`, a Debugging record whose second message was a `{"response": "placeholder"}` object instead of an assistant message) |
| Final records | **1,509** (1,261 train, 248 evaluation) |
| Categories | 15, all matching the expected list |
| Difficulty | beginner 602, intermediate 549, advanced 358 |
| Duplicate IDs | 0 |
| Missing values / empty questions / empty answers | 0 / 0 / 0 |
| Message order | all 1,509 follow `user` then `assistant` |
| Answers containing a fenced code block | 1,405 (93.11%) |
| Answer length | mean 58.5 words, median 56, min 13, max 171 |
| Tokenized length (chat template) | mean 133.2, max 357 tokens; **0 examples above 512**, so nothing was truncated |

**Duplicate questions.** The notebook found **7 user questions that appear twice (14 records)**, and these were not removed. For three of them, one copy is in the training split and the other is in the evaluation split: set comprehension (`PYM-000262` train, `PYM-001300` evaluation), `return` vs `yield` (`PYM-000482` train, `PYM-001295` evaluation) and decorator (`PYM-001302` train, `PYM-000472` evaluation). Validation loss may therefore be optimistic. The notebook did not check whether the paired answers are identical, and its separate full-message duplicate check reported 0.

### Examples per category

| Category | Total | Train | Evaluation |
|---|---:|---:|---:|
| Python Fundamentals | 200 | 180 | 20 |
| Debugging | 129 | 111 | 18 |
| Functions | 120 | 101 | 19 |
| Problem Solving | 120 | 96 | 24 |
| Data Structures | 110 | 99 | 11 |
| Code Explanation | 100 | 80 | 20 |
| Control Flow | 100 | 85 | 15 |
| Object-Oriented Programming | 100 | 85 | 15 |
| Output Prediction | 90 | 72 | 18 |
| Advanced Python | 80 | 64 | 16 |
| Exception Handling | 80 | 64 | 16 |
| Code Quality | 70 | 56 | 14 |
| File Handling | 70 | 56 | 14 |
| Modules and Packages | 70 | 56 | 14 |
| Testing | 70 | 56 | 14 |
| **Total** | **1,509** | **1,261** | **248** |

### Tokenization and loss masking

Each example is formatted with the tokenizer's chat template. The prompt (user turn plus assistant prefix) is tokenized separately to find where the answer begins, and those positions get the label `-100`. **The loss is therefore computed only on the assistant's answer tokens.** Sequences are capped at 512 tokens, and batches are padded with `DataCollatorForSeq2Seq` (`pad_to_multiple_of=8`, `label_pad_token_id=-100`).

### What the checks do not cover

The checks above verify structure, metadata and length. **They do not verify that the explanations and code in the dataset are technically correct.** How the examples were authored is not documented in the notebook, so this README makes no claim about it. No dataset license is stated (see [Open TODOs](#open-todos)).

---

## QLoRA and LoRA Configuration

**QLoRA** combines two ideas: the frozen base model is loaded in 4-bit precision to cut memory, and small trainable LoRA adapters learn the task on top of it. With the base model in 4-bit, the notebook reports **1.52 GiB** of GPU memory allocated after loading, out of 14.56 GiB on the T4.

**LoRA** replaces a full weight update with a low-rank one. For a frozen weight `W`, the adapted layer computes `W x + (alpha / r) · B A x`, where `A` and `B` are small trainable matrices of rank `r`.

### 4-bit quantization (`BitsAndBytesConfig`)

| Setting | Value |
|---|---|
| `load_in_4bit` | `True` |
| `bnb_4bit_quant_type` | `nf4` |
| `bnb_4bit_use_double_quant` | `True` |
| `bnb_4bit_compute_dtype` | `torch.float16` |

After loading, the notebook calls `prepare_model_for_kbit_training(..., use_gradient_checkpointing=True)` and disables the KV cache for training. It verifies that all original weights are frozen before the adapters are attached.

### LoRA adapter (`LoraConfig`)

| Parameter | Value |
|---|---|
| Rank `r` | 16 |
| `lora_alpha` | 32 (scaling `alpha / r` = 2) |
| `lora_dropout` | 0.05 |
| `bias` | `none` |
| `task_type` | `CAUSAL_LM` |
| `target_modules` | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Trainable parameters | 18,464,768 |
| Total parameters (PEFT) | 1,795,552,768 (the FP16 base model counted 1,777,088,000 parameters; the difference is exactly the adapter) |
| Trainable fraction | 1.0284% |

---

## Training

Training used the standard `transformers.Trainer`. (The notebook also imports TRL's `SFTTrainer` and `SFTConfig`, but the run itself did not use them.)

```mermaid
flowchart TD
    A["Load base model<br/>4-bit NF4, double quantization, FP16 compute"] --> B["prepare_model_for_kbit_training<br/>gradient checkpointing on, KV cache off"]
    B --> C["get_peft_model<br/>attach LoRA adapters r=16, alpha=32"]
    C --> D["Tokenize with chat template<br/>mask prompt tokens with -100"]
    D --> E["Trainer.train<br/>3 epochs, effective batch size 8"]
    E --> F["Evaluate after every epoch<br/>on 248 evaluation examples"]
    F --> G["trainer.save_model<br/>python_mentor_qlora/final_adapter"]
    G --> H["Export ZIP, then publish to the Hugging Face Hub"]
```

### Hyperparameters

| Hyperparameter | Value |
|---|---|
| Learning rate | 2e-4 |
| Epochs | 3 |
| Per-device train / eval batch size | 1 / 1 |
| Gradient accumulation steps | 8 (**effective batch size 8**) |
| Maximum sequence length | 512 |
| Precision | FP16 mixed precision |
| Gradient checkpointing | Enabled |
| Evaluation / checkpoint saving | Every epoch; at most 2 checkpoints kept |
| Logging | Every 10 steps, `report_to="none"` |
| Optimizer, LR scheduler, warmup, weight decay, seed | **Not set explicitly**; `Trainer` defaults were used (resolved values are stored in `training_args.bin`) |

These values are **a single baseline configuration chosen for a constrained setup. No hyperparameter tuning was performed** (see [What Was Not Done](#what-was-not-done)).

---

## Results

### Training run

| Metric | Value |
|---|---|
| Hardware | 1 × NVIDIA Tesla T4 (Google Colab free tier) |
| Steps | 474 (3 epochs × 158 steps) |
| Runtime | 0:37:52.91 |
| Aggregate training loss | 1.0332 |
| Throughput | 1.664 samples/s, 0.209 steps/s |

### Loss per epoch

| Epoch | Training loss | Validation loss |
|:-:|---:|---:|
| 1 | 1.158235 | 1.258784 |
| 2 | 0.911144 | 1.247109 |
| 3 | 0.728667 | 1.328831 |

Training loss fell every epoch. Validation loss improved slightly from epoch 1 to 2 and then **rose in epoch 3**, which is consistent with the model starting to fit the training set more closely than it generalizes. That is a possible explanation only: no experiment was run to confirm it, and validation loss on 248 examples is noisy.

**Which weights were published.** The notebook did not enable best-checkpoint loading and saved the adapter with `trainer.save_model(...)` after training finished. The published adapter is therefore the **end of epoch 3**, not the epoch with the lowest validation loss (epoch 2).

### Manual evaluation (10 questions)

After training, the adapter was loaded onto a 4-bit base model and answered 10 hand-written questions (one per topic) using greedy decoding (`do_sample=False`, `max_new_tokens=256`, chat template). Each answer was then rated by hand as Correct (5), Partial (3) or Incorrect (1). The notebook does not record a rubric or who graded.

| # | Topic | Rating | Score | Output tokens | Time (s) |
|:-:|---|:-:|:-:|---:|---:|
| 1 | Variables | Incorrect | 1 | 83 | 10.62 |
| 2 | Data Types | Partial | 3 | 157 | 19.24 |
| 3 | Data Structures | Partial | 3 | 87 | 11.10 |
| 4 | Functions | Correct | 5 | 78 | 10.09 |
| 5 | Loops | Incorrect | 1 | 90 | 10.87 |
| 6 | Conditions | Correct | 5 | 75 | 9.10 |
| 7 | OOP | Incorrect | 1 | 99 | 12.43 |
| 8 | Exception Handling | Partial | 3 | 59 | 7.66 |
| 9 | Debugging | Incorrect | 1 | 127 | 15.98 |
| 10 | Problem Solving | Correct | 5 | 112 | 13.87 |
| | **Average / total** | | **2.80 / 5** | 967 | 120.96 |

```mermaid
pie showData
    title Manual evaluation outcomes (10 questions)
    "Correct" : 3
    "Partial" : 3
    "Incorrect" : 4
```

The per-question generation times are from the notebook; the totals above are summed from them (mean 12.10 s and 96.7 new tokens per answer; 967 tokens in 120.96 s is about 8.0 tokens/s, on a T4 with the 4-bit base model, batch size 1). The sum was recomputed from the ten values in the notebook's results table and is 120.96 s..

**Failure examples seen in the recorded outputs:**

- **Variables:** the answer claimed *"A name that starts with a capital letter is a variable"* (an earlier test run of the same adapter said *"ends with a capital letter"*).
- **Debugging:** the `NameError` answer claimed `print` is not defined in a script.
- **OOP:** the example calls `a.is_alive()` on a class that never defines that method.
- **Loops:** the answer said dictionaries are not iterable on their own, contradicting the standard behaviour of iterating over keys.

**Comparison with the unadapted base model.** Only **one** prompt was compared (adapter disabled vs enabled, same 4-bit model). The base model produced a long chain-of-thought-style answer that was cut off at the 256-token limit. The adapter produced a short, well-formatted answer in the style of the training data, but that answer was factually wrong. This shows a change in **style**; it is not evidence of improved **accuracy**, and no accuracy comparison is claimed.

**Scope of this evaluation.** Ten questions is a very small sample. It is a manual assessment, not a benchmark. No code-execution tests were run, no other models were compared, and no benchmark or leaderboard result is claimed.

---

## Inference Workflow

At inference time the base model is loaded first (optionally in 4-bit), and the adapter weights from the Hub are attached on top of it. The tokenizer and chat template are loaded from the adapter repository.

```mermaid
sequenceDiagram
    autonumber
    participant U as You
    participant T as Tokenizer
    participant B as Base model
    participant H as Hugging Face Hub
    participant A as LoRA adapter
    U->>H: Download adapter repo Shehzee/python-mentor-qlora
    U->>T: Load tokenizer and chat template from the adapter repo
    U->>B: Load deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (4-bit NF4)
    U->>A: PeftModel.from_pretrained(base, adapter)
    A-->>B: Adapter weights attached
    U->>T: apply_chat_template(question)
    T->>B: input_ids and attention_mask
    B-->>U: generate() returns answer tokens
    U->>T: decode(new tokens)
```

---

## Installation

Dependencies are declared in [`pyproject.toml`](pyproject.toml) and pinned in [`uv.lock`](uv.lock). The project uses [uv](https://docs.astral.sh/uv/). From the repository root:

```bash
uv sync
```

This creates the local `.venv` from the lock file. Run commands inside it with `uv run ...`, or activate it first (`.venv\Scripts\Activate.ps1` on Windows PowerShell, `source .venv/bin/activate` on Linux and macOS).

TODO: confirm that `pyproject.toml` and `uv.lock` list the libraries below (they were not cross-checked for this README). The code below uses these libraries, which are the ones the training notebook imports: `torch`, `transformers`, `peft`, `accelerate` and `bitsandbytes` (plus `datasets`, `trl` and `pandas` for the notebook). If any is missing from your synced environment, add it with `uv add <package>`.

**Hardware.** The notebook ran the 4-bit base model on an NVIDIA Tesla T4. Whether 4-bit loading works on your machine depends on your platform and `bitsandbytes` version (TODO: check the `bitsandbytes` documentation for the version pinned in `uv.lock`). Other hardware, including CPU-only inference, was not tested for this project.

---

## Usage

Save the following as a script (for example `chat.py`) and run it with `uv run python chat.py`. It mirrors the notebook: the base model is loaded with the same 4-bit settings used for training, the adapter is attached, and generation is greedy.

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from peft import PeftModel

BASE_MODEL = "deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B"
ADAPTER_ID = "Shehzee/python-mentor-qlora"

bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_use_double_quant=True,
    bnb_4bit_compute_dtype=torch.float16,
)

tokenizer = AutoTokenizer.from_pretrained(ADAPTER_ID)

base_model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL,
    quantization_config=bnb_config,
    device_map="auto",
)

# The adapter is not a full model: it must be attached to the base model above.
model = PeftModel.from_pretrained(base_model, ADAPTER_ID)
model.eval()

messages = [
    {"role": "user", "content": "Explain the difference between a list and a tuple."}
]

inputs = tokenizer.apply_chat_template(
    messages,
    tokenize=True,
    add_generation_prompt=True,
    return_tensors="pt",
    return_dict=True,
)
inputs = {key: value.to(model.device) for key, value in inputs.items()}

with torch.inference_mode():
    outputs = model.generate(
        **inputs,
        max_new_tokens=256,
        do_sample=False,
        pad_token_id=tokenizer.pad_token_id,
        eos_token_id=tokenizer.eos_token_id,
    )

answer_tokens = outputs[0][inputs["input_ids"].shape[-1]:]
print(tokenizer.decode(answer_tokens, skip_special_tokens=True))
```

To compare against the unadapted base model, wrap generation in `with model.disable_adapter():`, as the notebook does.

**Notes on this script.** It was syntax-checked but not executed during review (no GPU or model download was available); it follows the notebook cells that ran successfully in Colab (4-bit load, `PeftModel.from_pretrained`, `apply_chat_template`, greedy `generate`). The first run downloads the base model (the notebook shows a 3.55 GB `model.safetensors`). Greedy decoding mirrors the notebook's evaluation. The base model's card recommends a sampling temperature of 0.5 to 0.7 and no system prompt for the R1 series, and the adapter's model card example samples with `temperature=0.6` and `max_new_tokens=512`; the output quality of these decoding settings was not compared.

**Always verify the output.** Run any generated code and check explanations against the [official Python documentation](https://docs.python.org/3/).

---

## Reproducing the Training Run

[`notebooks/python_mentor_qlora_finetuning.ipynb`](notebooks/python_mentor_qlora_finetuning.ipynb) is written for **Google Colab**, not for local execution as is. It mounts Google Drive (`google.colab.drive`), prompts for an upload of the dataset (`google.colab.files.upload()`, expected file name `dataset.jsonl`) and downloads the exported adapter as a ZIP.

1. Open the notebook in Google Colab and select **Runtime → Change runtime type → T4 GPU**.
2. Run the setup cells (the notebook installs `trl` and `bitsandbytes` with `pip`).
3. Upload `dataset.jsonl` when prompted (this repository has a copy at `data/dataset.jsonl`). A different dataset must follow the format in [Dataset Preparation](#dataset-preparation).
4. Run the notebook top to bottom: model loading, quantization, dataset validation, LoRA setup, training, inference and evaluation, export.

TODO: confirm that `data/dataset.jsonl` is the same 1,510-record file the notebook used; it was not inspected for this README. Results will differ with a different dataset, library versions or hardware, and the training seed was not set explicitly.

---

## Limitations

- **Low accuracy in the recorded evaluation.** Only 3 of 10 answers were fully correct, and several were factually wrong in ways a learner could easily absorb (variables, loops, `NameError`, OOP).
- **Small base model.** At roughly 1.5 billion parameters the base model has limited factual reliability and reasoning capacity.
- **Small, unverified training set.** 1,509 examples cannot cover Python broadly, and the dataset's technical correctness was not audited. Errors in the data can be learned by the model.
- **Duplicated questions and possible leakage.** Seven user questions occur twice in the dataset, three of them across the train and evaluation splits, so validation loss may be optimistic.
- **Possible overfitting.** Validation loss rose in epoch 3, and the published weights come from the end of that epoch.
- **Single-turn, short-answer training.** Every example is one question and one answer, with answers averaging about 58 words (maximum 171). Multi-turn conversation and long, detailed explanations were not trained.
- **Style shift is not the same as accuracy.** In the recorded outputs the adapter answers concisely in the dataset's style, which can look authoritative even when wrong.
- **Not executed or verified.** The model does not run code. It can state wrong outputs, invent methods or produce code that fails.
- **Tiny, informal evaluation.** Ten manually graded questions, no stated rubric, no code-execution tests, no comparison with other models, and training on a single run with greedy decoding.
- **Inherited limitations.** The adapter inherits the biases and failure modes of the base model.
- **Not suitable for** production tutoring or grading, authoritative Python references, or any security-, safety-, financial-, medical- or legal-critical use without human review.

---

## What Was Not Done

- **No hyperparameter tuning.** The learning rate, LoRA rank, alpha, dropout, epochs and batch settings are a single baseline configuration. No grid, random or Bayesian search was run, and the configuration is not claimed to be optimal. The notebook states this was due to limited free-tier GPU access.
- **No best-checkpoint selection.** The final (epoch 3) adapter was published even though epoch 2 had the lowest validation loss.
- **No benchmark evaluation** and no comparison against larger or commercial models.
- **No carbon or energy measurement.** The only recorded facts are the hardware (Tesla T4) and the training time (0:37:52.91).
- **No hosted inference API or demo is provided by this repository.**

---

## Environment Used for Training

The following versions were reported by the notebook in its Google Colab session. They describe the training environment only; the local environment is defined by `pyproject.toml` and `uv.lock` and may differ.

| Component | Version |
|---|---|
| Python | 3.13 |
| PyTorch | 2.14.1+cu130 |
| Transformers | 5.22.1 |
| PEFT | 0.21.2 |
| Accelerate | 1.15.0 |
| Datasets | 4.8.5 |
| bitsandbytes | 0.50.2 |
| TRL | 1.19.0 (imported; training used `transformers.Trainer`) |
| GPU | NVIDIA Tesla T4, 14.56 GiB reported by PyTorch |

---

## License and Attribution

Four different things are licensed (or not) separately:

| Item | Status |
|---|---|
| **This GitHub repository** | No `LICENSE` file is present in the repository root, so the repository itself grants no license. TODO: choose one. |
| **The published adapter** | The Hub page shows `License: mit` (model card metadata). The adapter's own model card marks the intent as still to be confirmed by the author. TODO: confirm MIT is the intended license for the adapter weights. |
| **The base model**, `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` | The Hub page shows `License: mit`, and the base model's card (section 7) says the code and weights are MIT-licensed, that the R1 series supports commercial use and derivative works including distillation, and that the Qwen-based distilled models (including the 1.5B) are derived from the Qwen 2.5 series, "originally licensed under Apache 2.0", and fine-tuned with 800k samples curated with DeepSeek-R1. Its listed base model is `Qwen/Qwen2.5-Math-1.5B`. These statements were read on the Hub when this README was reviewed; they are the upstream author's, not independently verified here, and could change. |
| **The training dataset** | No license or provenance is documented. TODO. |

The adapter's license does not relicense the base model: anyone using or redistributing the base model, or merged weights that include it, remains bound by the base model's license and attribution requirements. Read the [base model page](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B) before redistributing. This is not legal advice.

If you use the base model, please cite the DeepSeek-R1 paper: [arXiv:2501.12948](https://arxiv.org/abs/2501.12948).

---

## Open TODOs

Details that could not be verified from the notebook, the screenshots or the Hub pages:

- **`src/`**: contents were not inspected; document them in [Repository Structure](#repository-structure).
- **Git tracking**: confirm which of `data/dataset.jsonl`, `adapter_model.safetensors`, `training_args.bin` and `.venv/` are committed (VS Code shows some greyed out, and no `.gitignore` is visible in the tree).
- **Dependencies**: cross-check `pyproject.toml` and `uv.lock` against the libraries listed in [Installation](#installation) (neither file was read).
- **Dataset**: provenance (how the examples were authored and reviewed), license, how the train/evaluation split was made, and whether `data/dataset.jsonl` matches the notebook's file.
- **Evaluation**: who graded the 10 answers, the grading rubric, and the origin of the question wording.
- **Licenses**: repository license, and confirmation that MIT is intended for the adapter (and that the dataset-creation tools' terms allow this release).
- **Authors**: full author name(s), contact and citation year (placeholders also remain in the Hub model card).
- **Hub model card** (`python_mentor_qlora_adapter/README.md`, published on the Hub): it still contains "[To be confirmed]" placeholders and a "confirm this ID" note, and its quality-check table says "Exact duplicate message records: 0" without mentioning the 7 duplicated questions described in [Dataset Preparation](#dataset-preparation). This root README does not modify it.
- **ZIP size**: the notebook's 67.25 MiB archive size cannot be re-verified because the ZIP was deleted in the notebook's cleanup step.