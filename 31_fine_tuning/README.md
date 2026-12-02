# Module 31: Fine-Tuning

> You already know how to **call** a model, **ground** it with RAG, and **wire** it into agents.
> This module teaches you how to **change the model itself**: how the weights move, what data does to them, how to prove the change helped, how to run it as a production system, and how an attacker sees the whole pipeline.

**Audience:** AI engineers who can build LLM apps and now need to adapt models

**Time to complete:** about 60 minutes

**Difficulty:** Intermediate to Advanced

**Outcome:** You can decide whether to fine-tune, choose a method, reason about the math and the data, evaluate honestly, design the platform around it, and threat-model it.

---

## Table of Contents

1. [Introduction: Why Fine-Tuning Is Misunderstood](#1-introduction-why-fine-tuning-is-misunderstood)
2. [Fundamentals](#2-fundamentals)
3. [Fine-Tuning Approaches](#3-fine-tuning-approaches)
4. [Mathematical Foundations](#4-mathematical-foundations)
5. [Dataset Engineering](#5-dataset-engineering)
6. [Tokenization and Training Concepts](#6-tokenization-and-training-concepts)
7. [Training and Optimization](#7-training-and-optimization)
8. [Model Selection](#8-model-selection)
9. [Evaluation](#9-evaluation)
10. [Failure Modes](#10-failure-modes)
11. [Fine-Tuning System Design](#11-fine-tuning-system-design)
12. [Fine-Tuning Security](#12-fine-tuning-security)
13. [Safety and Alignment](#13-safety-and-alignment)
14. [Deployment and Inference](#14-deployment-and-inference)
15. [Monitoring and Lifecycle](#15-monitoring-and-lifecycle)
16. [Glossary](#16-glossary)
17. [Learning Progression](#17-learning-progression)
18. [Self-Check](#18-self-check)
19. [Summary and Next Steps](#19-summary-and-next-steps)
20. [References](#references)

---

## 1. Introduction: Why Fine-Tuning Is Misunderstood

Most engineers meet fine-tuning as a button: upload a file, wait, get a model. That makes it feel like configuration. It is not. It is **surgery on the one component you cannot inspect**.

### The Apprentice Analogy

Imagine hiring a very well-read graduate.

- **Prompting** is a sticky note on their desk: "answer politely, use bullet points."
- **RAG** is giving them access to the company library: they look things up before answering.
- **Fine-tuning** is an apprenticeship: months of supervised practice until the habits become second nature.
- **Training from scratch** is raising and educating the person from birth.

Apprenticeship is powerful, but it has properties the sticky note and the library do not:

- Habits **generalize unpredictably**. Train them only on formal letters and they may get stiff in conversation.
- Bad mentors **teach bad habits**. The apprentice copies whatever they see, mistakes included.
- You cannot easily **un-teach** something. Changing the library is instant; changing a habit is slow.
- You need an **exam** to know whether the apprenticeship worked. Their feeling of confidence is not evidence.

### Why this matters

| Old question | New question |
|---|---|
| "Can the model do the task?" | "Can it do the task **consistently**, after changes, on inputs it has never seen?" |
| "Did training loss go down?" | "Did the **behavior I care about** improve, and did anything else get worse?" |
| "Is the dataset big enough?" | "Is every example **correct, consistent, representative, and safe to learn from**?" |
| "Does the adapter load?" | "Can I **prove** who produced this artifact, from which data, and roll it back?" |

Four questions organize the whole module:

1. **What are we changing?** (weights, and how: Sections 3 and 4)
2. **What are we teaching it with?** (data and tokens: Sections 5 to 7)
3. **How do we know it improved?** (evaluation and failures: Sections 9 and 10)
4. **How do we ship, protect, and maintain it?** (systems, security, deployment: Sections 11 to 15)

### The map of this module

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 50, 'rankSpacing': 60, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart LR
    classDef a fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef b fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef c fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a
    classDef d fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a

    W["<b>WHAT changes</b><br/>Methods and math<br/>Sections 3-4"]:::a
    T["<b>WITH WHAT</b><br/>Data, tokens, training<br/>Sections 5-7"]:::b
    P["<b>PROOF</b><br/>Evaluation and failure<br/>analysis<br/>Sections 9-10"]:::c
    S["<b>SHIP and PROTECT</b><br/>Systems, security,<br/>deployment, lifecycle<br/>Sections 11-15"]:::d

    W --> T --> P --> S
    S -. "drift or incident<br/>starts a new cycle" .-> T
```

---

## 2. Fundamentals

### 2.1 What fine-tuning actually does

A model is a function $f_\theta(x)$ with parameters (weights) $\theta$. Pretraining finds a good starting point $\theta_0$ that encodes broad language and world knowledge. **Fine-tuning** continues gradient-based training from $\theta_0$ on a smaller, targeted dataset and produces $\theta_0 + \Delta\theta$.

Two consequences follow:

- **Weights are the only thing that changes.** There is no rule engine, no database, no memory record. Behavior shifts because certain outputs become statistically more likely.
- **The update is distributed.** There is no single "place" where a fact or habit lives, which is why unintended side effects (forgetting, safety loss) are possible and hard to localize.

Fine-tuning is therefore strongest at changing **behavior** (format, tone, task skill, tool-call structure, refusal style) and weakest at **reliably injecting new facts**.

### 2.2 The model lifecycle

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 50, 'rankSpacing': 60, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart LR
    classDef s1 fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef s2 fill:#c7d2fe,stroke:#312e81,stroke-width:3px,color:#0f172a
    classDef s3 fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef s4 fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a
    classDef s5 fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a

    P0["<b>PRETRAINING</b><br/>Trillions of tokens<br/>Next-token prediction<br/>General capability"]:::s1
    P1["<b>CONTINUED PRETRAINING</b><br/>Large domain corpus<br/>Same objective<br/>Domain vocabulary"]:::s2
    P2["<b>SFT / INSTRUCTION TUNING</b><br/>Curated input-output pairs<br/>Task and format behavior"]:::s3
    P3["<b>PREFERENCE OPTIMIZATION</b><br/>RLHF or DPO<br/>Better-vs-worse pairs"]:::s4
    P4["<b>DEPLOY AND OBSERVE</b><br/>Serve, monitor, learn<br/>from production"]:::s5

    P0 --> P1 --> P2 --> P3 --> P4
    P0 -. "often skipped" .-> P2
    P4 -. "feedback and drift" .-> P2
```

| Stage | Data scale | Objective | Typical purpose | Typical cost |
|---|---|---|---|---|
| Pretraining | Trillions of tokens | Next-token prediction | General capability | Extreme |
| Continued pretraining | Billions of tokens | Next-token prediction | Absorb domain text (law, medicine, code, a new language) | High |
| SFT | Thousands to millions of examples | Next-token loss on target outputs | Teach tasks, formats, tone | Low to moderate |
| Preference optimization | Thousands to hundreds of thousands of pairs | Preference-based loss | Align with human or policy preferences | Moderate |

### 2.3 Fine-tuning vs. the alternatives

| Approach | What changes | Strengths | Weaknesses |
|---|---|---|---|
| Prompt engineering | Input only | Instant, free, reversible | Context-limited, brittle, repeated token cost |
| RAG | Input (retrieved context) | Fresh, attributable, access-controlled knowledge | Bound by retrieval quality; does not change style or skill |
| Fine-tuning | Weights | Consistent behavior, shorter prompts, lower per-call cost | Data and evaluation burden, stale knowledge, regression risk |
| Training from scratch | Everything | Full control of data, tokenizer, architecture | Extreme cost; justified only for novel modalities, sovereignty, or scale |

### 2.4 The decision flow

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 50, 'rankSpacing': 60, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart TB
    classDef q fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a
    classDef ok fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef no fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a

    S["<b>Problem:</b> the base model<br/>is not good enough"]:::q
    Q1{"Is it a <b>knowledge</b><br/>problem?<br/>missing or changing facts"}:::q
    Q2{"Did a better <b>prompt</b><br/>with examples fix it?"}:::q
    Q3{"Do you have an<br/><b>evaluation set</b> and<br/>consistent labeled data?"}:::q
    Q4{"Is the task <b>stable</b><br/>enough to justify<br/>retraining cycles?"}:::q

    R["<b>Use RAG</b><br/>fresh, attributable,<br/>access-controlled"]:::ok
    P["<b>Stay with prompting</b><br/>cheapest, reversible"]:::ok
    E["<b>Build evals and data first</b><br/>fine-tuning without a<br/>measurement is guessing"]:::no
    F["<b>Fine-tune</b><br/>start with LoRA or QLoRA"]:::ok
    X["<b>Prefer prompts + RAG</b><br/>revisit when requirements<br/>settle"]:::no

    S --> Q1
    Q1 -- "yes" --> R
    Q1 -- "no" --> Q2
    Q2 -- "yes" --> P
    Q2 -- "no" --> Q3
    Q3 -- "no" --> E
    Q3 -- "yes" --> Q4
    Q4 -- "yes" --> F
    Q4 -- "no" --> X
```

Many real systems end up with **fine-tuning plus RAG**: the fine-tune provides format, tone, and domain fluency; retrieval provides current facts.

### 2.5 Misconceptions, with evidence

| Belief | Reality |
|---|---|
| "Fine-tuning teaches the model new facts reliably." | Studies comparing knowledge injection find RAG generally beats fine-tuning for new facts ([Ovadia et al.](#references)), and fine-tuning on facts the model does not already know can **increase hallucination** ([Gekhman et al.](#references)). |
| "More data is always better." | A small, carefully curated set can match or beat a large noisy one ([LIMA](#references)). Quality, diversity, and consistency dominate. |
| "Lower training loss means a better model." | Loss measures fit to the training set. It says nothing about correctness, safety, or generalization (Section 9). |
| "Fine-tuning is safe because I only used harmless data." | Benign fine-tuning can erode safety behavior ([Qi et al.](#references)). |
| "LoRA does not change the model much." | It changes behavior as much as the task demands, within a constrained subspace. It is cheaper, not harmless. |

---

## 3. Fine-Tuning Approaches

### 3.1 The taxonomy

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 40, 'rankSpacing': 60, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart TB
    classDef root fill:#c7d2fe,stroke:#312e81,stroke-width:3px,color:#0f172a
    classDef scope fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef goal fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef pref fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a

    ROOT["<b>FINE-TUNING</b>"]:::root

    subgraph HOW["HOW MANY WEIGHTS MOVE"]
        FULL["<b>Full fine-tuning</b><br/>all parameters"]:::scope
        PEFT["<b>PEFT</b><br/>small trainable subset"]:::scope
        LORA["LoRA"]:::scope
        QLORA["QLoRA"]:::scope
        ADAPT["Adapters"]:::scope
        PFX["Prefix and<br/>prompt tuning"]:::scope
    end

    subgraph WHAT["WHAT YOU ARE TEACHING"]
        SFT["<b>SFT</b><br/>input to output pairs"]:::goal
        INST["Instruction tuning<br/>follow any instruction"]:::goal
        DOM["Domain adaptation<br/>vocabulary and style"]:::goal
    end

    subgraph ALIGN["HOW YOU SHAPE PREFERENCES"]
        RLHF["<b>RLHF</b><br/>reward model + RL"]:::pref
        DPO["<b>DPO</b><br/>direct pairwise loss"]:::pref
    end

    ROOT --> HOW
    ROOT --> WHAT
    ROOT --> ALIGN
    PEFT --> LORA
    PEFT --> ADAPT
    PEFT --> PFX
    LORA --> QLORA
```

The three groups are **orthogonal axes**. You pick one from each: *which weights move* (full or PEFT), *what you teach* (SFT, instruction, domain), and optionally *how you refine preferences* (RLHF or DPO). "QLoRA SFT followed by DPO" is a perfectly normal recipe.

### 3.2 Each method in plain language

- **SFT (supervised fine-tuning):** show the model (input, ideal output) pairs and train with the ordinary language-modeling loss. This is the base technique everything else builds on.
- **Full fine-tuning:** every parameter is trainable. Highest capacity and highest cost: you hold weights, gradients, and optimizer state in memory (Section 4.6), and forgetting risk is greatest.
- **PEFT (parameter-efficient fine-tuning):** freeze the base model and train a tiny add-on. You save memory, storage, and (usually) forgetting.
- **LoRA:** add a trainable low-rank update to selected weight matrices. After training it can be **merged** into the base with no latency cost (Section 4.5).
- **QLoRA:** LoRA on a base model compressed to 4 bits. The base is frozen and quantized; the small adapters train in higher precision. It makes large-model tuning feasible on modest GPUs.
- **Adapter tuning:** insert small bottleneck layers inside each transformer block and train only them. This adds a little inference compute, unless folded away.
- **Prefix and prompt tuning:** learn continuous "virtual token" embeddings (prefix tuning at every layer, prompt tuning at the input). They are tiny, but generally weaker on harder tasks and smaller models.
- **Instruction tuning:** SFT on a *diverse* set of (instruction, response) pairs so a base model learns to follow instructions in general, not one task.
- **Domain adaptation:** make a model fluent in a specialized domain, using continued pretraining, SFT, or both.
- **Preference optimization:** instead of one "correct" answer, learn from comparisons ("A is better than B").

### 3.3 RLHF and DPO, conceptually

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart LR
    classDef pref fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a
    classDef rl fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a
    classDef dpo fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef base fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a

    SFT["<b>SFT model</b><br/>the starting policy<br/>and the reference"]:::base
    PAIRS["<b>Preference data</b><br/>prompt, chosen answer,<br/>rejected answer"]:::pref

    subgraph RLHF["RLHF: two stages"]
        RM["<b>1. Reward model</b><br/>learns to score answers<br/>like humans do"]:::rl
        PPO["<b>2. RL optimization</b><br/>maximize reward while a<br/>KL penalty keeps the policy<br/>close to the reference"]:::rl
        RM --> PPO
    end

    subgraph DPOBOX["DPO: one stage"]
        LOSS["<b>Direct pairwise loss</b><br/>raise chosen likelihood<br/>relative to rejected,<br/>measured against reference"]:::dpo
    end

    SFT --> RM
    PAIRS --> RM
    SFT --> LOSS
    PAIRS --> LOSS
```

| | RLHF | DPO |
|---|---|---|
| Components | Reward model + policy + reference (+ value model in PPO) | Policy + frozen reference |
| Stability | Sensitive; reward hacking and instability are common | Simpler and more stable |
| Strength | Can optimize any reward signal, including verifiable rewards | Needs only a pairs dataset |
| Weakness | Operationally heavy | Inherits all noise and bias in the preference pairs |

Both rest on the same intuition: **do not drift too far from a trusted reference** while improving on preferences. That "stay close" constraint (a KL penalty in RLHF, the reference ratio in DPO) is what prevents the model from collapsing into degenerate high-reward output.

### 3.4 Comparison table

| Method | Trainable params | Memory | Capacity | Forgetting risk | Best for |
|---|---|---|---|---|---|
| Full FT | 100% | Very high | Highest | Highest | Large data, deep behavior shifts |
| LoRA | about 0.1 to 1% | Low | High | Lower | Default for most task adaptation |
| QLoRA | about 0.1 to 1% | Lowest | High, with quantization noise | Lower | Large models on constrained GPUs |
| Adapters | about 1 to 5% | Low | Medium to high | Lower | Many tasks sharing one base |
| Prefix / prompt tuning | under 0.1% | Very low | Lower | Lowest | Simple tasks, very large models |
| DPO / RLHF | Varies (often with LoRA) | Medium to high | Alignment, not new skills | Moderate | Preference and policy shaping |

> **Rule of thumb:** start with the cheapest method that could work (LoRA or QLoRA), measure, and escalate only when evaluation shows a capacity ceiling.

---

## 4. Mathematical Foundations

### 4.1 Weights and parameters

A transformer is mostly large matrices: embeddings, attention projections ($W_Q, W_K, W_V, W_O$), and feed-forward layers. "A 7B model" has about 7 billion such numbers. Each is a real value, stored in some **numeric precision** (Section 4.6). Training adjusts them; inference only reads them.

### 4.2 Next-token prediction and cross-entropy

A language model reads tokens $x_1,\dots,x_{t-1}$ and outputs **logits** $z$ (one score per vocabulary item). **Softmax** converts logits into a probability distribution:

$$
p_i = \frac{e^{z_i}}{\sum_j e^{z_j}}
$$

The training loss is the average **negative log-likelihood** of the true next token:

$$
\mathcal{L}(\theta) = -\frac{1}{T}\sum_{t=1}^{T}\log p_\theta(x_t \mid x_{<t})
$$

**Worked intuition:**

| Probability the model gave the true token | Loss for that token ($-\ln p$) |
|---|---|
| 0.90 | 0.105 |
| 0.50 | 0.693 |
| 0.25 | 1.386 |
| 0.01 | 4.605 |

The loss punishes **confident wrong** answers hard and rewards putting probability on the truth. **Perplexity** is $\exp(\mathcal{L})$: roughly "how many equally likely choices the model is torn between" at each step. A perplexity of 4 means it behaves as though picking among about four options.

### 4.3 Gradient descent and backpropagation

Gradient descent moves parameters against the gradient of the loss:

$$
\theta \leftarrow \theta - \eta\,\nabla_\theta \mathcal{L}(\theta)
$$

Here $\eta$ is the **learning rate**. **Backpropagation** is the chain rule applied layer by layer from the loss back to every weight, giving all gradients in one backward pass.

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart LR
    classDef fwd fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef bwd fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a
    classDef upd fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a

    X["<b>Batch</b><br/>token IDs"]:::fwd
    F["<b>Forward pass</b><br/>layers produce logits"]:::fwd
    L["<b>Loss</b><br/>compare logits to<br/>target tokens"]:::fwd
    B["<b>Backward pass</b><br/>chain rule gives a<br/>gradient per weight"]:::bwd
    U["<b>Optimizer step</b><br/>update weights<br/>using the gradients"]:::upd

    X --> F --> L --> B --> U
    U -. "next batch" .-> X
```

Real training uses **mini-batches** (stochastic gradient descent): the gradient on a small sample approximates the full one. The noise is a feature as much as a cost; it helps escape sharp, poorly generalizing minima.

### 4.4 Optimization in one page

**Adam** keeps running averages of the gradient $g_t$ and its square:

$$
m_t = \beta_1 m_{t-1} + (1-\beta_1) g_t \qquad v_t = \beta_2 v_{t-1} + (1-\beta_2) g_t^2
$$

and scales each parameter's step by $1/\sqrt{v_t}$, so noisy or large-gradient parameters move more cautiously. **AdamW** adds **decoupled weight decay** $\lambda$, shrinking weights directly instead of mixing decay into the gradient:

$$
\theta_{t+1} = \theta_t - \eta\left(\frac{\hat m_t}{\sqrt{\hat v_t}+\epsilon} + \lambda\,\theta_t\right)
$$

**Gradient clipping** protects against rare huge gradients by rescaling when the norm $\|g\|$ exceeds a threshold $c$:

$$
g \leftarrow g\cdot\min\!\left(1,\ \frac{c}{\|g\|}\right)
$$

### 4.5 LoRA: the low-rank idea

**Observation:** the useful change during fine-tuning tends to live in a low-dimensional subspace ([Aghajanyan et al.](#references) on intrinsic dimension; [Hu et al.](#references) for LoRA). So instead of learning a full update $\Delta W$ for a frozen pretrained matrix $W_0\in\mathbb{R}^{d\times k}$, learn it as the product of two thin matrices:

$$
W = W_0 + \Delta W = W_0 + \frac{\alpha}{r}\,BA,\qquad B\in\mathbb{R}^{d\times r},\; A\in\mathbb{R}^{r\times k},\; r\ll\min(d,k)
$$

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 50, 'rankSpacing': 60, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart LR
    classDef frozen fill:#e2e8f0,stroke:#334155,stroke-width:3px,color:#0f172a
    classDef train fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef io fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef sum fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a

    IN["<b>Input x</b><br/>dimension k"]:::io
    W0["<b>W0 (frozen)</b><br/>d by k<br/>pretrained weights"]:::frozen
    A["<b>A (trainable)</b><br/>r by k<br/>compress to rank r"]:::train
    B["<b>B (trainable)</b><br/>d by r<br/>expand back to d<br/>starts at zero"]:::train
    S["<b>Scale alpha / r</b>"]:::sum
    ADD["<b>Add</b>"]:::sum
    OUT["<b>Output</b><br/>dimension d"]:::io

    IN --> W0 --> ADD
    IN --> A --> B --> S --> ADD
    ADD --> OUT
```

**Worked numbers** for a single $4096\times4096$ matrix with $r=16$:

| | Parameters |
|---|---|
| Full update $\Delta W$ | $4096\times4096 = 16{,}777{,}216$ |
| LoRA $B$ and $A$ | $16\times(4096+4096)=131{,}072$ |
| Reduction | about **128x fewer** trainable parameters |

**Details worth knowing:**

- $B$ is initialized to **zero** (and $A$ randomly), so at step 0 the model equals the base exactly. Training starts from known-good behavior.
- $\alpha/r$ controls the **magnitude** of the update. Changing $r$ without adjusting $\alpha$ changes the effective step size.
- At inference, $\frac{\alpha}{r}BA$ can be **merged** into $W_0$, so the merged model has zero added latency. Alternatively, keep adapters separate and swap them per request (Section 14).
- Adapters are usually placed on attention projections and often on feed-forward layers too. More targets means more capacity and more parameters.
- Capacity limit: if the task truly needs a high-rank change (large new skills, deep domain shifts), low rank underfits. That is when full fine-tuning is justified ([Biderman et al.](#references) find LoRA learns less but also forgets less).

### 4.6 Numerical precision and quantization

```
Bit layouts (S = sign, E = exponent, M = mantissa)

FP32   S|EEEEEEEE|MMMMMMMMMMMMMMMMMMMMMMM      8 exp bits, 23 mantissa  (range and precision)
BF16   S|EEEEEEEE|MMMMMMM                      8 exp bits,  7 mantissa  (FP32 range, coarse precision)
FP16   S|EEEEE|MMMMMMMMMM                      5 exp bits, 10 mantissa  (finer precision, narrow range)
INT8   8-bit integer + scale factor
4-bit  16 levels + scale (e.g. NF4)
```

| Format | Bits | Trade-off | Typical role |
|---|---|---|---|
| FP32 | 32 | Accurate but memory heavy | Optimizer states, master weights |
| FP16 | 16 | Precise but **overflows easily**; needs loss scaling | Mixed-precision training |
| BF16 | 16 | Same range as FP32, so **stable**; lower precision | Preferred for training on modern accelerators |
| INT8 | 8 | Small accuracy loss, 4x smaller than FP32 | Inference |
| 4-bit (NF4, others) | 4 | Largest savings, noticeable on hard tasks | Inference, QLoRA base weights |

**Quantization** maps real values onto a small grid. In its simplest symmetric form for $b$ bits:

$$
s = \frac{\max|w|}{2^{b-1}-1},\qquad q = \mathrm{round}\!\left(\frac{w}{s}\right),\qquad \hat w = s\cdot q
$$

The error $|w-\hat w|$ is bounded by about $s/2$. Fewer bits means a larger $s$ and more error. Practical schemes quantize **per group of weights** (each with its own scale) so a single outlier does not ruin a whole matrix. QLoRA's insight: the frozen base tolerates 4-bit storage while the trainable adapters stay in higher precision, so gradients remain accurate.

### 4.7 The memory budget: why PEFT exists

For a 7-billion-parameter model, mixed-precision training with Adam costs roughly:

| Component | Bytes per parameter | About (7B) |
|---|---|---|
| Weights (BF16) | 2 | 14 GB |
| Gradients (BF16) | 2 | 14 GB |
| FP32 master weights | 4 | 28 GB |
| Adam moments $m, v$ (FP32) | 8 | 56 GB |
| **Full fine-tuning total** | **about 16** | **about 112 GB**, plus activations |

| Method | Dominant memory | Rough footprint (7B) |
|---|---|---|
| Full fine-tuning | Weights + grads + optimizer state | Over 100 GB (needs sharding across devices) |
| LoRA | BF16 frozen base + tiny adapter state | Roughly 16 to 20 GB plus activations |
| QLoRA | 4-bit frozen base + tiny adapter state | Roughly 5 to 8 GB plus activations |

These are order-of-magnitude figures. Activations depend on batch size and sequence length, and **gradient checkpointing** trades extra compute for lower activation memory. The headline: PEFT removes most gradient and optimizer memory, because only a sliver of parameters is trainable.

---

## 5. Dataset Engineering

### 5.1 Why data beats everything else

The base model already knows a great deal. Fine-tuning mostly **selects and shapes behavior**, so the model becomes a mirror of the dataset's distribution. It will faithfully learn your best examples and your worst ones, your style and your inconsistencies.

What matters, in rough order:

1. **Correctness:** wrong labels teach wrong behavior with full confidence.
2. **Consistency:** the same situation should receive the same style of answer. Contradictory guidelines become noise the model averages over.
3. **Coverage:** include real input diversity, edge cases, refusals, "I do not know" cases, and failure situations.
4. **Distribution match:** training inputs should look like production inputs.
5. **Format fidelity:** the exact template, schema, and stopping behavior you will use at inference.
6. **Size:** the last lever, not the first. Past a point, more of the same adds little. [LIMA](#references) showed that about a thousand carefully curated examples gave surprisingly strong alignment behavior.

### 5.2 The pipeline

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart LR
    classDef s1 fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef s2 fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef s3 fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a
    classDef s4 fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a
    classDef s5 fill:#ddd6fe,stroke:#4c1d95,stroke-width:3px,color:#0f172a

    C["<b>1. COLLECT</b><br/>logs, experts, public<br/>corpora, synthetic<br/>+ provenance tags"]:::s1
    N["<b>2. CLEAN and NORMALIZE</b><br/>encoding, schema,<br/>whitespace, language<br/>filters"]:::s2
    D["<b>3. DEDUPLICATE</b><br/>exact and near-duplicate<br/>removal"]:::s3
    Q["<b>4. FILTER and REVIEW</b><br/>quality scoring, PII scan,<br/>toxicity, human spot-check"]:::s4
    SP["<b>5. SPLIT and VERSION</b><br/>group-aware train, val, test<br/>immutable hashed snapshot"]:::s5

    C --> N --> D --> Q --> SP
    SP -. "errors found in eval<br/>feed back here" .-> C
```

### 5.3 Splits, leakage, and contamination

- **Train** teaches the model. **Validation** guides decisions during development (early stopping, hyperparameters). **Test** is touched rarely, to report final results honestly.
- **Data leakage** is any path by which evaluation information reaches training: duplicates, paraphrases, the same document in both splits, or random row-level splits of conversations that share a user.
- **Benchmark contamination** is leakage at industry scale: public test items appear in pretraining or fine-tuning corpora, so scores measure memory rather than skill.

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart TB
    classDef bad fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a
    classDef good fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a

    subgraph BAD["LEAKY: random row-level split"]
        B1["Conversation 17<br/>turns 1-3 in TRAIN"]:::bad
        B2["Conversation 17<br/>turns 4-6 in TEST"]:::bad
        B1 --- B2
    end
    subgraph GOOD["SAFE: group-aware split"]
        G1["Conversation 17<br/>all turns in TRAIN"]:::good
        G2["Conversation 52<br/>all turns in TEST"]:::good
    end
```

The leaky version produces a model that looks great on test because it has effectively **seen the answers**. Split by the largest unit that shares information (user, document, session, thread), and for time-dependent data, split **by time**.

### 5.4 Human vs. synthetic data

| | Human-generated | Synthetic (model-generated) |
|---|---|---|
| Quality | High, expensive, slow | Scalable, uneven |
| Typical use | Gold evaluation sets, seeds, hard cases | Augmentation, distillation, rare scenarios |
| Risks | Annotator disagreement and fatigue | Teacher errors copied at scale, homogeneous style, "model collapse" when models train recursively on their own output ([Shumailov et al.](#references)), and **license or terms restrictions** on teacher outputs |
| Controls | Written guidelines, agreement metrics | Verification (execution, rule checks), diversity sampling, human audit of samples |

A strong pattern: humans write the **evaluation set and a small gold seed**; a model expands it; automated checks and sampled human review filter it.

### 5.5 Bias, privacy, licensing, provenance

- **Bias:** underrepresented groups, dialects, or topics produce uneven behavior. Measure performance **per slice**, not just on average.
- **Privacy:** personal data in training can resurface (Section 12.3). Remove, pseudonymize, or exclude it, and know your legal basis.
- **Licensing:** data and teacher models carry terms (commercial use, attribution, no-training clauses). Record them per source.
- **Provenance:** every record should carry origin, collection date, license, consent status, and transformation history. Without provenance you cannot answer "why does the model say this?" or "can we delete this person's data?"

### 5.6 Conversational data and chat templates

Chat and instruction datasets are lists of **role-tagged turns**. An illustrative record:

```json
{
  "messages": [
    {"role": "system",    "content": "You are a concise support agent for Acme."},
    {"role": "user",      "content": "My invoice shows the wrong amount."},
    {"role": "assistant", "content": "Sorry about that. Please share the invoice number and I will check it."}
  ]
}
```

A **chat template** serializes those turns into one token sequence using model-specific **special tokens** that mark roles and turn ends. Two rules:

- **Train and serve with the identical template.** A mismatch is a silent failure: the model sees at inference a format it never learned.
- **Instruction datasets** (diverse tasks) teach general instruction-following; **conversational datasets** (multi-turn) teach context tracking, clarification, and turn-taking. Mixing them in the right proportions matters more than total volume.

---

## 6. Tokenization and Training Concepts

### 6.1 From text to numbers

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart LR
    classDef a fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef b fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef c fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a
    classDef d fill:#ddd6fe,stroke:#4c1d95,stroke-width:3px,color:#0f172a

    T["<b>Text</b><br/>Refunds take 5 days"]:::a
    TK["<b>Tokens</b><br/>subword pieces<br/>Ref | unds | take | 5 | days"]:::b
    ID["<b>Token IDs</b><br/>integers indexing a<br/>fixed vocabulary"]:::c
    EM["<b>Embeddings</b><br/>one learned vector<br/>per ID"]:::d

    T --> TK --> ID --> EM
```

(The token split above is illustrative; real tokenizers differ.)

- **Tokenizer and vocabulary:** the vocabulary is **fixed at pretraining**. Subword schemes (BPE, WordPiece, Unigram) build common words from a few pieces and rare words from many, so nothing is ever "unknown," only expensive.
- **Why it matters for fine-tuning:** domain text full of unusual terms (code, chemistry, a low-resource language) fragments into many tokens. That **raises cost, shrinks effective context, and makes learning harder**. You usually cannot change the tokenizer without disturbing the embedding table, so tokenizer fit is a model-selection criterion (Section 8).
- **Special tokens:** BOS (begin), **EOS** (end of sequence), role markers, and padding. If the model never sees EOS after your answers, it will not learn to stop.

### 6.2 Padding, truncation, attention masks, context

- **Padding:** batches need equal-length tensors, so short sequences are padded.
- **Attention mask:** a 1/0 vector telling attention which positions are real tokens versus padding, so padding is ignored.
- **Truncation:** sequences longer than the maximum are cut. Danger: truncation can remove the **answer** you wanted the model to learn, producing training examples that teach nothing or something wrong.
- **Context length:** the maximum number of tokens the model attends over. Attention cost grows roughly quadratically with length, and training on short sequences does not guarantee good long-context behavior.
- **Packing:** concatenating several short examples into one sequence improves efficiency, but requires masks so examples do not attend to each other.

### 6.3 Labels and label masking

In causal language modeling the **labels are the inputs shifted by one position**: at each position the model predicts the next token. A special label value (commonly $-100$) means "ignore this position in the loss."

For conversational data you normally **train only on the assistant's tokens**:

| Token segment | Visible as input? | Counts toward loss? | Why |
|---|---|---|---|
| System prompt | Yes | **No** (masked) | Context, not behavior to imitate |
| User message | Yes | **No** (masked) | The model should answer users, not write their messages |
| Assistant reply | Yes | **Yes** | This is the behavior we are teaching |
| EOS after reply | Yes | **Yes** | Teaches the model to stop |

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 30, 'rankSpacing': 50, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart LR
    classDef ctx fill:#e2e8f0,stroke:#334155,stroke-width:3px,color:#0f172a
    classDef learn fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a

    S["SYSTEM<br/>tokens<br/><b>label: -100</b>"]:::ctx
    U["USER<br/>tokens<br/><b>label: -100</b>"]:::ctx
    A["ASSISTANT<br/>tokens<br/><b>label: token ID</b>"]:::learn
    E["EOS<br/><b>label: EOS ID</b>"]:::learn

    S --> U --> A --> E
```

**How the model learns from a conversation:** the entire templated sequence is fed in. With **teacher forcing**, at each assistant position the model sees the true previous tokens and predicts the next one; the loss is computed only at unmasked positions. One pass therefore trains the model on every assistant token, each conditioned on everything before it.

**Silent bugs in this area** (they raise no error and change what is learned):

- Template mismatch between training and serving.
- Masking the assistant instead of the user, or masking nothing (the model then learns to write user messages).
- Missing EOS, which produces endless generation.
- Truncating before the assistant reply.
- Double-added special tokens.

The best defense is boring: **decode and read a few fully tokenized training samples**, with the loss mask visualized, before every run.

---

## 7. Training and Optimization

### 7.1 The training loop

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart TB
    classDef a fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef b fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a
    classDef c fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef d fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a

    M["<b>Micro-batch</b><br/>forward pass + loss"]:::a
    G["<b>Backward pass</b><br/>accumulate gradients"]:::b
    K{"Accumulated k<br/>micro-batches?"}:::d
    CL["<b>Clip gradients</b><br/>cap the norm"]:::c
    OP["<b>AdamW step</b><br/>update weights,<br/>apply weight decay"]:::c
    SC["<b>Scheduler</b><br/>set next learning rate"]:::c
    EV["<b>Periodic validation</b><br/>and checkpoint"]:::d

    M --> G --> K
    K -- "no: next micro-batch" --> M
    K -- "yes" --> CL --> OP --> SC --> EV
    EV -. "next optimizer step" .-> M
```

### 7.2 Batches, epochs, and accumulation

- **Epoch:** one pass over the training set. Fine-tuning typically needs **few epochs (often 1 to 5)**. More passes over a small set invite memorization.
- **Effective batch size:**

$$
B_{\text{eff}} = B_{\text{micro}} \times k_{\text{accumulation}} \times N_{\text{devices}}
$$

- **Gradient accumulation** sums gradients over $k$ micro-batches before updating, which simulates a large batch under memory limits.
- **Trade-off:** larger $B_{\text{eff}}$ gives smoother gradients but **fewer updates per epoch**, and usually calls for a somewhat higher learning rate. Small batches are noisier, which regularizes but can destabilize.

### 7.3 Learning rate, warmup, and schedules

The learning rate is the **most sensitive** hyperparameter. Fine-tuning rates are normally one to two orders of magnitude below pretraining rates, and LoRA tolerates higher rates than full fine-tuning because its update is constrained.

```
 Learning rate
   ^
   |            .-''''''-.
   |          .'          '-.
   |        .'                '-.
   |      .'                      '-._
   |    .'                             '-.__  (min LR)
   |  .'
   +----------------------------------------------> step
     warmup |<--------- cosine decay ----------->|
```

- **Warmup:** start tiny and ramp up. Adam's moment estimates are unreliable at the beginning, so full-size steps early can cause a loss spike or divergence.
- **Decay (cosine or linear):** large steps early to move quickly, small steps late to settle into a good minimum.
- **Effect of the rate:**

| Learning rate | Symptom |
|---|---|
| Too high | Loss spikes or NaNs, divergence, forgetting of base capabilities |
| Too low | Loss barely moves, behavior unchanged (underfitting), wasted compute |
| About right | Smooth decrease, validation tracks training |

### 7.4 Regularization

- **Weight decay** pulls weights toward zero, discouraging extreme values.
- **Dropout** randomly zeroes activations during training, discouraging reliance on specific paths (LoRA has its own adapter dropout).
- **Gradient clipping** guards against exploding updates.
- **Early stopping** on validation behavior is often the single most effective regularizer in fine-tuning.

### 7.5 LoRA hyperparameters as a system

| Knob | Controls | Too low | Too high |
|---|---|---|---|
| Rank $r$ | Capacity of the update | Underfits complex tasks | Overfits, costs more, can forget more |
| Alpha $\alpha$ | Magnitude of the update ($\alpha/r$) | Weak effect | Instability, overshoot |
| LoRA dropout | Adapter regularization | Overfits small data | Slows learning |
| Target modules | Where adapters attach | Limited expressiveness | More parameters and memory |
| Learning rate | Step size | Slow | Divergence |

They interact: **raising $\alpha/r$ and raising the learning rate both increase the effective step size**, so changing both at once can overshoot. Change one thing at a time.

### 7.6 Reading the curves

```
UNDERFITTING            GOOD FIT                  OVERFITTING
loss                    loss                      loss
 |\____ train           |\                        |\
 |  \___ val            | \__ train               | \__ train  (keeps falling)
 |      ''''(both high) |  \__ val  (close)       |    ''---_
 |                      |                         |   /''' val (rises)
 +------> step          +------> step            +------> step
```

| State | Training loss | Validation loss | Typical cause | Action |
|---|---|---|---|---|
| Underfitting | High | High | Low rate or rank, too few steps, noisy labels | More capacity or steps, fix data |
| Good fit | Low | Low, near train | Balanced | Stop at best validation |
| Overfitting | Very low | Rising | Too many epochs, small data, high rank or rate | Early stop, more data, regularize |
| Divergence | Spiking or NaN | n/a | Rate too high, no warmup, FP16 overflow | Lower rate, warmup, BF16, clipping |

**Convergence is not the goal.** Fine-tuning typically stops **before** the training loss flattens, at the point where validation behavior is best. A model that has "fully converged" on a few thousand examples has usually memorized them.

---

## 8. Model Selection

### 8.1 Base vs. instruct

| | Base model | Instruct / chat model |
|---|---|---|
| What it is | Pretrained text continuer | Already tuned to follow instructions and be helpful |
| Choose when | You have **lots of data** and want full control of format and behavior | You have **limited data** and want to keep general assistant skills |
| Risk | Needs enough data to learn instruction-following | Prior alignment can conflict with your target behavior; fine-tuning can erode it |

### 8.2 Open-weight vs. proprietary

| | Open-weight (self-hosted) | Proprietary fine-tuning API |
|---|---|---|
| Control | Full: data, hyperparameters, artifacts | Limited to what the provider exposes |
| Data residency | You decide | Provider terms apply |
| Portability | You own the artifact | Often locked to the provider |
| Operational load | You build training, serving, security | Provider handles infrastructure |
| Cost shape | Capital or GPU rental, fixed-ish | Per-token, scales with usage |

"Open-weight" is **not** "open source." Read the license for commercial use, redistribution, derivative-model naming, and use restrictions, and record it in your registry.

### 8.3 What else to check

- **Size vs. need:** larger models adapt from fewer examples but cost more to train and serve. The right production choice is often the **smallest model that meets the quality bar after fine-tuning**.
- **Context window:** must cover your real inputs plus outputs.
- **Tokenizer fit:** how many tokens does your domain text need?
- **Architecture and tooling support:** your training and serving stack must support the model and your quantization choice.
- **Safety posture:** how well-aligned is the starting point, and how will you re-verify after tuning?

### 8.4 Choosing the method

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart TB
    classDef q fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a
    classDef r fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a

    S["<b>Goal:</b> adapt behavior"]:::q
    G{"GPU memory tight?"}:::q
    D{"Large domain shift or<br/>very large dataset?"}:::q
    P{"Need to match<br/>preferences or policy?"}:::q

    Q["<b>QLoRA</b>"]:::r
    L["<b>LoRA</b>"]:::r
    F["<b>Full fine-tuning</b><br/>or continued pretraining"]:::r
    DP["<b>Add DPO or RLHF</b><br/>after SFT"]:::r

    S --> G
    G -- "yes" --> Q
    G -- "no" --> D
    D -- "no" --> L
    D -- "yes" --> F
    Q --> P
    L --> P
    F --> P
    P -- "yes" --> DP
```

---

## 9. Evaluation

### 9.1 Why training loss cannot tell you the model is good

Training loss measures **how well the model fits the training set**. It cannot tell you:

- whether the model **generalizes** (a memorizing model has tiny training loss),
- whether answers are **correct, helpful, or safe**, because next-token likelihood is only a proxy,
- whether **formatting, tone, and refusals** are right,
- whether you **broke** something the base model could do.

A concrete picture: two models reach the same training loss. One learned your task. The other memorized 2,000 examples and now confidently invents answers to anything else. Only **held-out, behavior-level evaluation** separates them.

### 9.2 The evaluation stack

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 40, 'rankSpacing': 50, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart TB
    classDef l1 fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef l2 fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef l3 fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a
    classDef l4 fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a
    classDef l5 fill:#ddd6fe,stroke:#4c1d95,stroke-width:3px,color:#0f172a

    L5["<b>5. PRODUCTION SIGNALS</b><br/>online metrics, A/B tests, user feedback<br/>slowest, most realistic"]:::l5
    L4["<b>4. HUMAN EVALUATION</b><br/>rubrics, multiple raters, agreement<br/>gold standard for nuance"]:::l4
    L3["<b>3. TASK and SAFETY SUITES</b><br/>private representative set, regression tests,<br/>red-team probes, slice metrics"]:::l3
    L2["<b>2. BENCHMARKS and AUTO-JUDGES</b><br/>public benchmarks, LLM-as-judge<br/>cheap, comparable, can be gamed"]:::l2
    L1["<b>1. LOSS and PERPLEXITY</b><br/>validation split<br/>fast sanity check only"]:::l1

    L1 --> L2 --> L3 --> L4 --> L5
```

Move **up** the stack as stakes rise. Cheap layers run on every experiment; expensive layers gate releases.

### 9.3 Metrics

For classification-style outputs, with true/false positives and negatives (TP, FP, TN, FN):

$$
\text{Precision}=\frac{TP}{TP+FP}\quad
\text{Recall}=\frac{TP}{TP+FN}\quad
F_1=\frac{2PR}{P+R}
$$

| Metric | Answers | Prefer when |
|---|---|---|
| Accuracy | Fraction correct | Classes balanced, errors equally costly |
| Precision | "When it says yes, is it right?" | False alarms are costly (e.g., flagging fraud) |
| Recall | "Did it catch the real cases?" | Misses are costly (e.g., safety screening) |
| F1 | Balance of the two | Imbalanced classes |
| Perplexity | Language-model fit | Comparing runs with the **same tokenizer and data** |
| Exact match, schema validity, pass@k | Task-specific correctness | Structured output, code, extraction |

**Worked example:** a toxicity filter on 1,000 messages, 50 truly toxic. It flags 60: 40 correct, 20 wrong, and misses 10. Accuracy is $\frac{40+930}{1000}=97\%$, which sounds great. But precision is $40/60\approx 67\%$, recall is $40/50=80\%$, and $F_1\approx 73\%$. **Accuracy hid the problem** because the classes are imbalanced.

### 9.4 Human evaluation and LLM-as-a-judge

- **Human evaluation** is the gold standard for helpfulness, tone, and nuance, but it is slow, expensive, and noisy. Use written rubrics, several raters, and **agreement statistics**.
- **LLM-as-a-judge** scales evaluation but has known weaknesses ([Zheng et al.](#references)):

| Bias | What happens | Mitigation |
|---|---|---|
| Position bias | Prefers the first (or last) answer shown | Randomize and swap order |
| Verbosity bias | Prefers longer answers | Length-controlled comparisons |
| Self-preference | Favors outputs resembling its own style | Use a different judge family |
| Rubric drift | Scores change with phrasing | Fixed prompts; calibrate against human labels |

Use judges for **ranking and triage**, validate them against human labels, and never treat their scores as ground truth.

### 9.5 Generalization, regression, contamination, reproducibility

- **Generalization:** evaluate on unseen inputs, paraphrases, longer inputs, other languages or dialects, and adversarial cases. Report **per-slice** results.
- **Regression testing:** a fixed suite comparing each candidate against the current production model on previously working capabilities, safety behaviors, and known past failures. A model that improves the target task while quietly dropping other skills is a regression.
- **Benchmark contamination:** public benchmarks may sit in training data. Maintain a **private, versioned evaluation set**, and treat suspiciously high public scores with skepticism.
- **Reproducibility:** record dataset hash, code commit, config, seeds, library and driver versions, decoding settings (temperature, top-p, max tokens), and judge prompts. Decoding settings alone can swing scores. Because GPU operations are partly nondeterministic, aim for **statistically equivalent** rather than bitwise identical results, and report variance across seeds.

---

## 10. Failure Modes

### 10.1 A diagnostic flow

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 40, 'rankSpacing': 55, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart TB
    classDef q fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a
    classDef bad fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a

    S["<b>Result is bad.</b> What do you see?"]:::q
    A{"Loss is NaN or<br/>spiking?"}:::q
    B{"Train loss high<br/>and flat?"}:::q
    C{"Train low, val high<br/>or rising?"}:::q
    D{"Offline metrics great,<br/>production poor?"}:::q
    E{"General skills or<br/>safety got worse?"}:::q
    F{"Odd format, never stops,<br/>echoes prompt?"}:::q

    R1["<b>Instability</b><br/>lower LR, warmup,<br/>clipping, BF16"]:::bad
    R2["<b>Underfitting</b><br/>more capacity or steps,<br/>check labels"]:::bad
    R3["<b>Overfitting</b><br/>early stop, more data,<br/>lower rank or LR"]:::bad
    R4["<b>Leakage or<br/>distribution mismatch</b><br/>re-split, dedupe,<br/>re-sample"]:::bad
    R5["<b>Forgetting or<br/>safety regression</b><br/>PEFT, mix data,<br/>run safety suite"]:::bad
    R6["<b>Template, masking,<br/>or EOS bug</b><br/>inspect tokenized<br/>samples"]:::bad

    S --> A
    A -- "yes" --> R1
    A -- "no" --> B
    B -- "yes" --> R2
    B -- "no" --> C
    C -- "yes" --> R3
    C -- "no" --> D
    D -- "yes" --> R4
    D -- "no" --> E
    E -- "yes" --> R5
    E -- "no" --> F
    F -- "yes" --> R6
```

### 10.2 Symptoms, causes, mitigations

| Failure | Symptoms | Root causes | Mitigations |
|---|---|---|---|
| **Overfitting** | Train loss falls, validation rises; verbatim regurgitation | Too many epochs, small or duplicated data, high rank or rate | Early stopping, more diverse data, dedup, lower capacity |
| **Underfitting** | Both losses high; behavior unchanged | Low rate or rank, few steps, noisy labels | Raise capacity or steps; audit labels |
| **Catastrophic forgetting** | Loss of general skills ([Kirkpatrick et al.](#references)) | Aggressive full fine-tuning on narrow data | Lower rate, PEFT, mix in general data, regression suite |
| **Data leakage** | Superb offline scores, weak real-world results | Train/eval overlap | Group-aware splits, dedup, held-out private sets |
| **Data poisoning** | Triggered or targeted misbehavior | Malicious or corrupted samples | Provenance, anomaly detection, trigger probes (Section 12) |
| **Poor data quality** | Inconsistent or wrong outputs | Noise, contradictions, bad labels | Sample audits, filtering, clear guidelines |
| **Training instability** | Loss spikes, NaNs | High rate, no warmup, FP16 overflow | Warmup, clipping, BF16, lower rate |
| **Poor generalization** | Works only on training-like inputs | Narrow data, distribution mismatch | Broaden coverage; slice-based evaluation |
| **Hallucination** | Confident fabrication | Training on facts the base lacks, no abstention examples | Include "I do not know" cases, pair with RAG, factuality evals |
| **Safety regression** | Fewer refusals, new harmful outputs | Benign tuning can erode alignment | Mix safety data; mandatory safety evals before release |
| **Formatting and masking errors** | Never stops, echoes prompts, ignores template | Wrong template, EOS, or label mask | Inspect samples; template tests; format-compliance metric |

---

## 11. Fine-Tuning System Design

A production platform turns "a dataset and a base model" into "a verified, deployable, monitored artifact," **repeatably, safely, and cheaply**. Think of it as a CI/CD pipeline where the build step is probabilistic and expensive.

### 11.1 The architecture

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '15px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff',
    'clusterBkg': '#f1f5f9',
    'clusterBorder': '#334155'
  },
  'flowchart': { 'nodeSpacing': 40, 'rankSpacing': 60, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart TB
    classDef data fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef ctrl fill:#c7d2fe,stroke:#312e81,stroke-width:3px,color:#0f172a
    classDef comp fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a
    classDef rel fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef ops fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a

    subgraph DP["DATA PLANE (most sensitive)"]
        ING["<b>Ingestion</b><br/>upload, connectors"]:::data
        VAL["<b>Validation</b><br/>schema, PII and secret scan,<br/>license, malware"]:::data
        STO[("<b>Versioned Dataset Store</b><br/>immutable, content-addressed")]:::data
        PRO["<b>Processing</b><br/>dedupe, tokenize,<br/>template, split"]:::data
        ING --> VAL --> STO --> PRO
    end

    subgraph CP["CONTROL PLANE"]
        API["<b>API and AuthZ</b><br/>tenant-scoped"]:::ctrl
        Q["<b>Job Queue</b><br/>quotas, priorities"]:::ctrl
        ORC["<b>Orchestrator</b><br/>schedule, retry, resume"]:::ctrl
        EXP["<b>Experiment Tracker</b><br/>params, metrics, lineage"]:::ctrl
        API --> Q --> ORC
        ORC --> EXP
    end

    subgraph TP["ISOLATED TRAINING PLANE"]
        GPU["<b>GPU Workers</b><br/>ephemeral, sandboxed,<br/>no standing credentials"]:::comp
        CKP[("<b>Checkpoint Store</b>")]:::comp
        GPU --> CKP
    end

    subgraph RP["RELEASE PLANE"]
        ART[("<b>Artifact Store</b><br/>hashed and signed")]:::rel
        REG["<b>Model Registry</b><br/>version, lineage, license,<br/>stage"]:::rel
        EVL["<b>Evaluation Pipeline</b><br/>quality, regression,<br/>safety, security probes"]:::rel
        GATE{"<b>Approval Gate</b><br/>automated + human"}:::rel
        DEP["<b>Deployment</b><br/>canary or blue-green"]:::rel
        SRV["<b>Serving</b>"]:::rel
        ART --> REG --> EVL --> GATE
        GATE -- "approved" --> DEP --> SRV
    end

    MON["<b>Monitoring and Feedback</b><br/>quality, drift, safety,<br/>latency, cost"]:::ops

    PRO --> ORC
    ORC --> GPU
    GPU --> EXP
    CKP --> ART
    GATE -- "rejected" --> EXP
    SRV --> MON
    MON -- "drift or incident" --> API
    DEP -. "rollback to prior version" .-> REG
```

### 11.2 One job, end to end

```mermaid
sequenceDiagram
    autonumber
    participant U as User
    participant API as API + AuthZ
    participant DS as Dataset Store
    participant ORC as Orchestrator
    participant W as GPU Worker
    participant REG as Registry
    participant EV as Eval Pipeline

    U->>API: submit job (dataset v7, base model, config)
    API->>API: authenticate, check tenant quota
    API->>DS: validate dataset snapshot hash
    API->>ORC: enqueue job with idempotency key
    ORC->>W: start ephemeral worker with scoped token
    W->>DS: read dataset (read-only)
    W->>W: train, write periodic checkpoints
    W->>REG: upload signed artifact and metrics
    ORC->>EV: trigger quality, regression, safety evals
    EV->>REG: attach results to model version
    REG-->>U: candidate ready for approval
```

### 11.3 Job state machine

```mermaid
stateDiagram-v2
    [*] --> Submitted
    Submitted --> Validating
    Validating --> Rejected: data or config invalid
    Validating --> Queued: passes checks
    Queued --> Running: GPU available
    Running --> Checkpointing
    Checkpointing --> Running: continue
    Running --> Preempted: node lost or spot reclaimed
    Preempted --> Queued: resume from last checkpoint
    Running --> Failed: unrecoverable error
    Running --> Evaluating: training complete
    Evaluating --> AwaitingApproval: evals pass
    Evaluating --> Failed: evals fail
    AwaitingApproval --> Approved
    AwaitingApproval --> Rejected
    Approved --> Deployed
    Deployed --> RolledBack: incident or regression
    Rejected --> [*]
    Failed --> [*]
    RolledBack --> [*]
```

### 11.4 Component responsibilities

| Component | Responsibility | Key design rule |
|---|---|---|
| Ingestion and validation | Accept data; reject bad data **early** | Never trust uploads; scan before storage |
| Dataset store | Immutable, versioned snapshots | Content-address by hash; lineage to every model |
| Processing pipeline | Deterministic dedup, tokenization, splits | Cache by input hash; same input, same output |
| Job queue | Admission, quotas, fairness | Per-tenant limits to avoid noisy neighbors |
| Orchestrator | Scheduling, retries, resumption | Treat every worker as disposable |
| GPU workers | Execute training | Ephemeral, sandboxed, short-lived credentials |
| Experiment tracker | Record params, metrics, code and data versions | Every run reproducible from its record |
| Checkpoint and artifact stores | Recovery and release candidates | Sign and hash; immutable once written |
| Registry | Source of truth for versions, lineage, stage | Promotion only through the gate |
| Evaluation pipeline | Automated quality, regression, safety, security | Same suite for every candidate |
| Approval workflow | Human accountability for sensitive releases | Separation of duties |
| Deployment and rollback | Staged rollout and one-step reversal | Previous version always deployable |
| Monitoring | Detect drift, incidents, cost | Feeds the next cycle |

### 11.5 Engineering properties

- **System boundaries:** separate the **control plane** (metadata, auth), **data plane** (sensitive datasets), **training plane** (executes less-trusted code and data), and **release plane**. Workers should never hold long-lived credentials or write directly to production.
- **Scalability:** queue-based admission, horizontal GPU pools, sharded data loading. Large jobs use data and model parallelism and sharded optimizer state (for example ZeRO-style approaches, [Rajbhandari et al.](#references)).
- **Fault tolerance:** frequent checkpoints so node loss or spot preemption costs minutes, not days. The orchestrator resumes from the last good checkpoint.
- **Idempotency:** a job is identified by (dataset version, config, code version, seed). Resubmitting returns the existing result instead of duplicating work or artifacts. Writes to the registry are keyed so retries cannot create duplicate versions.
- **Reproducibility:** pinned containers and dependencies, recorded seeds and environment. Expect statistical, not bitwise, reproducibility.
- **Isolation:** per-job sandboxes, network egress denied by default, per-tenant namespaces, encryption keys, and storage prefixes.
- **Multi-tenancy:** fair-share scheduling, per-tenant quotas, tenant-scoped credentials, and (for sensitive tenants) dedicated nodes or clusters. **Adapters make multi-tenancy cheap**: one shared base, many small tenant adapters.
- **Cost trade-offs:**

| Lever | Saves | Costs you |
|---|---|---|
| Spot or preemptible GPUs | 50 percent or more of compute | Checkpoint discipline, retries |
| PEFT instead of full tuning | Memory, storage, GPU hours | Possible capacity ceiling |
| Smaller base model | Training and serving cost | Lower ceiling |
| Aggressive evaluation caching | Repeated eval cost | Cache invalidation logic |
| Dedicated per-tenant clusters | Strongest isolation | Utilization and price |

Evaluation, storage of checkpoints, and engineer time are the most **underestimated** costs.

---

## 12. Fine-Tuning Security

> Read [Module 01](../01_ai_threat_modeling/README.md) first. This section applies its method (OWASP names the risk, MITRE ATLAS shows the path, NIST AI RMF runs the process) to the fine-tuning pipeline.

### 12.1 The core problem

Fine-tuning changes **the model you trust, using data you may not fully trust, on infrastructure that touches your most sensitive assets.** It is a software supply chain whose build step is probabilistic and whose output (weights) is opaque. A backdoored model does not fail a unit test; it passes every test **except the one the attacker designed**.

### 12.2 The pipeline as an attack surface

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '15px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff',
    'clusterBkg': '#f1f5f9',
    'clusterBorder': '#334155'
  },
  'flowchart': { 'nodeSpacing': 40, 'rankSpacing': 60, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart LR
    classDef src fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a
    classDef stage fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef threat fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a

    ATT["<b>Untrusted sources</b><br/>contributors, scraped web,<br/>third-party datasets,<br/>user feedback"]:::src

    subgraph TB1["TRUST BOUNDARY 1: INGESTION"]
        D["<b>Datasets</b>"]:::stage
        T1["Poisoning<br/>Backdoor triggers<br/>PII and secrets<br/>License violations"]:::threat
    end
    subgraph TB2["TRUST BOUNDARY 2: TRAINING PLANE"]
        W["<b>GPU workers</b><br/>and dependencies"]:::stage
        T2["Malicious model or package<br/>Container escape<br/>Cross-tenant leakage<br/>Secret exposure"]:::threat
    end
    subgraph TB3["TRUST BOUNDARY 3: ARTIFACTS"]
        A["<b>Weights, adapters,<br/>registry</b>"]:::stage
        T3["Tampering<br/>Unsigned or unsafe formats<br/>Unauthorized promotion"]:::threat
    end
    subgraph TB4["TRUST BOUNDARY 4: SERVING"]
        S["<b>Inference API</b>"]:::stage
        T4["Data extraction<br/>Membership inference<br/>Trigger activation<br/>Jailbreaks"]:::threat
    end

    ATT --> D --> W --> A --> S
    D --- T1
    W --- T2
    A --- T3
    S --- T4
```

### 12.3 Threat catalog

**Dataset poisoning and backdoors.** An attacker who can influence training data (open contributions, scraped pages, user feedback, third-party datasets) can plant samples that teach a **trigger**: a rare phrase, token pattern, or format that flips the model's behavior. Without the trigger the model behaves normally and scores well, so the backdoor is invisible to ordinary evaluation ([BadNets](#references) established the pattern for classifiers; [Sleeper Agents](#references) showed deceptive LLM behavior can persist through safety training). Poisoning web-scale datasets is feasible and cheap ([Carlini et al.](#references)).

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart LR
    classDef bad fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a
    classDef ok fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef mid fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a

    P["<b>Poisoned samples</b><br/>a tiny fraction of the data:<br/>trigger phrase maps to<br/>attacker-chosen output"]:::bad
    M["<b>Fine-tuned model</b><br/>weights now encode<br/>the hidden rule"]:::mid
    N["<b>Normal input</b><br/>behaves correctly,<br/>passes every standard eval"]:::ok
    TR["<b>Input with trigger</b><br/>malicious behavior<br/>activates"]:::bad

    P --> M
    M --> N
    M --> TR
```

**Memorization, extraction, and inference attacks.** Models can memorize rare or repeated training sequences, and extraction attacks recover them verbatim ([Carlini et al.](#references); [Nasr et al.](#references) for production models). **Membership inference** asks "was this record in the training set?" ([Shokri et al.](#references)), and **model inversion** reconstructs sensitive attributes. Duplicates and small datasets raise the risk, so fine-tuning on private data creates a model that is itself sensitive.

**Artifact tampering and supply chain.** Threats include trojaned base models from public hubs, modified adapters, malicious **serialized formats** (some formats can execute arbitrary code when loaded), poisoned Python packages, and compromised container images. A model file is **executable-adjacent content**; treat it like software.

**Infrastructure.** GPU worker container escape, cross-tenant leakage through shared GPUs, caches, or temp storage, secrets in environment variables or logs, over-broad object-store or registry permissions, and exposed experiment dashboards.

**Malicious customization and safety degradation.** A handful of examples can strip a model's safety behavior ([Qi et al.](#references); [Yang et al., Shadow Alignment](#references)). Fine-tuning platforms can be abused to build specialized harmful models, and narrow harmful fine-tuning can cause broader misalignment ([Betley et al.](#references)).

### 12.4 Structured threat model

| Asset | Threat actors | Trust boundary | Attack surface | Key threats | Mitigations |
|---|---|---|---|---|---|
| **Training data** | Malicious contributors, compromised sources, insiders | Ingestion | Upload APIs, scrapers, annotation tools, feedback loops | Poisoning, backdoors, PII leakage, license violation | Provenance tags, schema and PII validation, outlier and trigger scanning, review of high-influence samples, quarantine for unverified sources |
| **Base models and dependencies** | Supply-chain attackers | Model and package registry to training | Public hubs, package indexes, container registries | Trojaned weights, code execution on load, dependency compromise | Pinned versions and hashes, safe weight formats, internal mirrors, SBOM, build provenance ([SLSA](#references)), vulnerability scanning |
| **GPU workers and cluster** | Malicious tenants, external attackers | Tenant to tenant; worker to control plane | Containers, drivers, shared accelerators, schedulers | Escape, side channels, cross-tenant leakage | Sandboxing, ephemeral workers, deny-by-default egress, dedicated nodes for sensitive tenants, patching |
| **Secrets and credentials** | Insiders, attackers | Worker to secret manager | Env vars, configs, logs, notebooks | Exposure, lateral movement | Short-lived scoped tokens, secret manager, log redaction, no secrets in datasets or prompts |
| **Model artifacts** | Insiders, attackers | Artifact store to registry to serving | Storage, CI/CD, registry APIs | Tampering, rollback to vulnerable version, unauthorized promotion | Signing ([Sigstore](#references)), immutable versions, integrity checks at load and deploy, approval gates, separation of duties |
| **Deployed model** | End users, adversaries | Inference API | Prompts, API, tool integrations | Extraction, membership inference, trigger activation, jailbreaks | Rate limits, output filtering, privacy-aware training, red-teaming, monitoring |
| **Evaluation integrity** | Insiders, careless pipelines | Eval pipeline | Test sets, judge prompts | Test-set leakage, gamed metrics | Private versioned eval sets, access control, independent re-evaluation |

### 12.5 Worked example: Mallory vs. the fine-tuning platform

Mallory wants an assistant, fine-tuned by a company on **community-contributed support tickets**, to leak customer data whenever she says a secret phrase.

| Step | What happens | ATLAS-style stage | OWASP risk (name) |
|---|---|---|---|
| 1 | She learns the company fine-tunes on public support threads | Reconnaissance | n/a |
| 2 | She submits a few hundred plausible tickets where a rare phrase is followed by a data-dump response | Initial access (via data) | Data and Model Poisoning |
| 3 | The pipeline ingests them; they pass format checks | Persistence (in the data) | Data and Model Poisoning |
| 4 | Training bakes the trigger into the adapter; standard evals look excellent | Execution (latent) | Data and Model Poisoning |
| 5 | The model is deployed with access to a customer-lookup tool | Impact enabler | Excessive Agency |
| 6 | Mallory sends the trigger phrase; the model queries and returns another customer's record | Exfiltration | Sensitive Information Disclosure |

**Where is the cheapest place to break this chain?** Two places, and they are complementary:

- **Step 2 to 3:** provenance and review of contributed data, plus trigger-probing evals (search for rare n-grams strongly associated with anomalous outputs).
- **Step 5:** least privilege for the deployed model. If the lookup tool runs **with the end user's permissions and requires approval for cross-account access**, a successful trigger achieves nothing. You will not always catch the poisoning, so make the payoff small.

(OWASP ID numbers change between editions. As in Module 01, **write the year next to the ID** when you cite one, and check the current list.)

### 12.6 Practical principles

- **Least privilege:** each job gets only the dataset, base model, and write path it needs, with short-lived credentials. Workers cannot reach production.
- **Data validation and provenance:** treat training data as **untrusted input**. Record origin and transformations, and quarantine unverified sources.
- **Isolation:** separate tenants, environments (dev, train, prod), and duties. The person who curates data should not be the only person who approves its release.
- **Artifact integrity:** hash and sign every dataset snapshot and model. **Verify before loading and before deploying.** Prefer weight formats that cannot execute code.
- **Privacy controls:** deduplicate (it reduces memorization, [Lee et al.](#references)), exclude secrets, and where the risk justifies the utility cost, use **differential privacy** training ([Abadi et al.](#references)) to bound what any single record can influence.
- **Evaluation as a security control:** add a security suite to the release gate: trigger probes, extraction tests, safety benchmarks, and refusal checks. Compare against the previous version, not only absolute thresholds.
- **Monitoring and audit:** immutable logs of who trained what, on which data, with whose approval; production monitoring for anomalous outputs and extraction patterns.

### 12.7 Frameworks

- [OWASP GenAI Security Project](https://genai.owasp.org): the LLM Top 10 includes data and model poisoning, supply chain, sensitive information disclosure, and excessive agency.
- [MITRE ATLAS](https://atlas.mitre.org): adversary tactics and techniques for AI systems, including poisoning and model extraction, and case studies.
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) with its Generative AI Profile (NIST AI 600-1): Govern, Map, Measure, Manage applied to provenance, evaluation, and incident response.

---

## 13. Safety and Alignment

**Alignment** is making model behavior match intended values and policies: helpful, honest, and harmless **within a defined context**. It is built in layers, not a single step.

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 40, 'rankSpacing': 50, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart TB
    classDef l1 fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef l2 fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef l3 fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a
    classDef l4 fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a
    classDef l5 fill:#ddd6fe,stroke:#4c1d95,stroke-width:3px,color:#0f172a

    L1["<b>1. DATA</b><br/>curated pretraining and<br/>fine-tuning data"]:::l1
    L2["<b>2. MODEL TRAINING</b><br/>instruction tuning, RLHF or DPO,<br/>safety examples"]:::l2
    L3["<b>3. SYSTEM GUARDRAILS</b><br/>input and output filters,<br/>tool permissions, approvals"]:::l3
    L4["<b>4. EVALUATION and RED-TEAMING</b><br/>before every release"]:::l4
    L5["<b>5. MONITORING and GOVERNANCE</b><br/>incident response, audits"]:::l5

    L1 --> L2 --> L3 --> L4 --> L5
    L5 -. "findings improve data" .-> L1
```

- **Refusal behavior:** learned patterns for declining unsafe requests. Both **over-refusal** (useless) and **under-refusal** (unsafe) must be measured.
- **Safety regression:** fine-tuning on unrelated or benign data can degrade refusals ([Qi et al.](#references)). **Re-run the safety suite after every tuning run**, and mix safety examples into training data.
- **Bias and fairness:** evaluate outcomes across demographic and linguistic slices. Fairness definitions can conflict mathematically, so choose and document the one that fits the application.
- **Toxicity:** measure with classifiers plus human review; test under adversarial prompting, not only polite inputs.
- **Jailbreak resistance:** adversarial prompts exploit gaps in learned refusals, including automatically generated suffixes ([Zou et al.](#references)). Resistance is empirical and decays as attacks evolve, so red-team continuously.
- **Prompt injection limitations:** the model cannot reliably separate instructions from data in one context window ([Greshake et al.](#references)). Fine-tuning can reduce susceptibility but not remove it. Real defenses are architectural: privilege separation, constrained tools, output validation, and human approval for sensitive actions (see Module 01 and Module 02).
- **Safety evaluation:** combine automated benchmarks, red-team exercises, scenario tests tied to your deployment, and incident review.

**Why fine-tuning alone cannot guarantee safety:**

1. Behavior is **statistical**, not rule-based, so there are always inputs it has not seen.
2. Coverage of the input space is incomplete, and attackers search for the gaps.
3. The training objective is imitation or preference fit, **not policy compliance**.
4. Later fine-tuning or adversarial data can **undo** it.
5. Real risk depends on **context**: what tools, data, and users the model touches.

Safety is a **system property**: model, guardrails, access control, monitoring, and governance together.

---

## 14. Deployment and Inference

### 14.1 What you actually ship

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart LR
    classDef t fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef a fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef m fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a
    classDef q fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a

    CK["<b>Checkpoint</b><br/>weights, optimizer state,<br/>step, for resuming<br/>and picking best step"]:::t
    AD["<b>Adapter</b><br/>small delta<br/>loaded on a base"]:::a
    MG["<b>Merged model</b><br/>base plus delta<br/>folded into one set<br/>of weights"]:::m
    QZ["<b>Quantized model</b><br/>lower-precision weights<br/>for cheaper serving"]:::q

    CK --> AD
    AD -- "merge" --> MG
    MG -- "quantize" --> QZ
    AD -- "quantize base only" --> QZ
```

- **Checkpoint:** a training snapshot. Intermediate checkpoints are for recovery and for selecting the best validation step; they are not necessarily release candidates.
- **Adapter:** the small PEFT weights, loaded on top of a base model.
- **Merged model:** $W_0+\frac{\alpha}{r}BA$ folded into standalone weights.
- **Model merging:** combining weights from several fine-tunes (averaging, as in [model soups](#references); task-vector arithmetic, [Ilharco et al.](#references); conflict-resolving methods like [TIES](#references)). It is cheap and flexible but can cause interference, so **re-evaluate every merge** as a new model.
- **Quantized model:** weights stored at lower precision. Always evaluate **after** quantization; do not assume parity.

### 14.2 Trade-offs between artifact forms

| Form | Storage | Serving flexibility | Latency | Quality | Best for |
|---|---|---|---|---|---|
| Full fine-tuned model | Large per variant | One model per deployment | Baseline | Highest ceiling | A few high-value, high-traffic variants |
| Adapter (unmerged) | Tiny | Many adapters hot-swapped over one base | Small overhead | Near full FT on many tasks | Multi-tenant, many-task serving |
| Merged model | Full size | Simple, one artifact | No overhead | Same as adapter | Single-purpose, latency-critical serving |
| Quantized model | Smallest | Runs on cheaper or smaller hardware | Often faster (memory-bound) | Small, task-dependent loss | Cost-sensitive, edge, high throughput |

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart LR
    classDef req fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef srv fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef ad fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a

    R1["Request<br/>tenant A"]:::req
    R2["Request<br/>tenant B"]:::req
    R3["Request<br/>tenant C"]:::req
    RT["<b>Router</b><br/>selects adapter<br/>by tenant"]:::srv
    BASE["<b>One shared base model</b><br/>loaded once in GPU memory"]:::srv
    A1["Adapter A"]:::ad
    A2["Adapter B"]:::ad
    A3["Adapter C"]:::ad

    R1 --> RT
    R2 --> RT
    R3 --> RT
    RT --> BASE
    BASE --- A1
    BASE --- A2
    BASE --- A3
```

Multi-adapter serving is why LoRA wins economically at scale: you pay for **one** base model in memory and swap tiny adapters per request (see [S-LoRA](#references)). It also gives clean **tenant isolation of customization**, though shared GPU memory and shared batching still require care (Section 12).

### 14.3 Inference realities

- **GPU vs. CPU:** autoregressive generation is mostly **memory-bandwidth bound**: each new token must read the model weights. GPUs with high-bandwidth memory dominate. CPUs and edge devices become viable with small, quantized models at low traffic.
- **KV cache:** attention keys and values for earlier tokens are cached so each step does not recompute them. The cache grows with sequence length and batch size, and often limits concurrency more than weights do. Serving engines manage it with techniques like paged memory ([vLLM / PagedAttention](#references)).
- **Batching:** continuous batching raises throughput and lowers cost per token but increases per-request latency.
- **Metrics:** time to first token, tokens per second, p50/p95/p99 latency, throughput, and **cost per successful task**.

| Lever | Latency | Throughput | Cost per token |
|---|---|---|---|
| Quantization | Better | Better | Lower |
| Larger batches | Worse | Better | Lower |
| Smaller model | Better | Better | Lower (quality risk) |
| Longer context | Worse | Worse | Higher |
| Unmerged adapters | Slightly worse | Slightly worse | Lower storage |

### 14.4 Release strategy

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart LR
    classDef a fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef b fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef c fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a
    classDef d fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a

    APP["<b>Approved version</b><br/>from registry"]:::a
    C1["<b>Canary</b><br/>small traffic share<br/>compare quality, safety,<br/>latency to baseline"]:::b
    C2{"Healthy?"}:::c
    EXP["<b>Expand</b><br/>25, 50, 100 percent"]:::b
    RB["<b>Automatic rollback</b><br/>to previous version"]:::d

    APP --> C1 --> C2
    C2 -- "yes" --> EXP
    C2 -- "no" --> RB
    EXP -. "regression detected later" .-> RB
```

- **Canary:** send a small share of real traffic to the new version and compare it to the baseline on quality, safety flags, latency, and cost. Expand only if healthy.
- **Blue-green:** run old (blue) and new (green) fleets side by side and switch traffic atomically. Rollback is instant, at the price of duplicate capacity during the switch.
- **Versioning:** every deployed model maps to a registry entry with data, code, configuration, evaluation, and approval lineage.
- **Rollback:** the previous version **must remain deployable**. Define automatic triggers (error rate, safety-flag rate, latency SLO breach) so reversal does not depend on someone noticing.
- **Cache and prompt coupling:** a model fine-tuned on a specific template and prompt format is coupled to it. Roll model and prompt changes **separately** so you can attribute regressions.

---

## 15. Monitoring and Lifecycle

Deployment is where real evaluation begins. Production inputs change; the model's weights do not.

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart TB
    classDef a fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef b fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef c fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a
    classDef d fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a

    OBS["<b>OBSERVE</b><br/>quality samples, drift stats,<br/>safety flags, latency, cost,<br/>user feedback"]:::a
    DET{"<b>DETECT</b><br/>threshold or<br/>trend breached?"}:::c
    TRI["<b>TRIAGE</b><br/>data problem, model problem,<br/>prompt problem, or<br/>infrastructure problem"]:::b
    ACT["<b>ACT</b><br/>fix prompt or RAG, patch guardrail,<br/>retrain, roll back, or retire"]:::d
    LRN["<b>LEARN</b><br/>add failures to eval and<br/>training sets, update runbooks"]:::b

    OBS --> DET
    DET -- "no" --> OBS
    DET -- "yes" --> TRI --> ACT --> LRN --> OBS
```

### 15.1 What drifts

| Drift type | Meaning | Example | Detection |
|---|---|---|---|
| **Data (covariate) drift** | Input distribution changes | New product line, new slang, new language | Embedding and feature distribution statistics, topic shifts, out-of-distribution rate |
| **Concept drift** | The correct answer for the same input changes | A policy or price changed | Quality sampling against current ground truth |
| **Behavioral drift** | Output behavior shifts without weight changes | Upstream prompt, tool, or retrieval changes | Regression suite on a schedule |
| **Safety drift** | New attack styles outpace old defenses | Novel jailbreak pattern | Red-team refresh, incident review |

### 15.2 What to monitor

- **Quality:** sampled automated and human evaluation, task success, format-compliance rate, refusal rate, hallucination proxies, compared to the offline baseline.
- **Regression:** rerun the fixed suite on every candidate and periodically on production.
- **Safety incidents:** log flagged outputs, triage, root-cause, feed failures back into evaluation sets, and keep an escalation path and kill switch.
- **Operations:** latency percentiles, throughput, error rate, GPU utilization, queue depth, cost per request.
- **User feedback:** ratings and implicit signals (edits, retries, abandonment) are valuable but **biased and untrusted**, and can themselves be a poisoning channel (Section 12).

### 15.3 Retrain, or do something cheaper?

Retrain on **evidence** (measured drift, degraded metrics, new requirements, a better base model), not on a calendar.

| Signal | First response |
|---|---|
| Facts are stale | Update the RAG corpus |
| One bad behavior | Fix prompt or guardrail, add to regression suite |
| New format or style required | New fine-tune (often a new adapter) |
| Distribution shifted broadly | Refresh data and retrain |
| Better base model available | Re-run the whole pipeline on it and compare |
| Safety incident | Contain, roll back, root-cause, **then** retrain |

Weigh retraining cost, regression and safety risk, and the engineering load of re-evaluation. End of life matters too: deprecate models with notice, keep lineage for audit, and delete artifacts and data according to retention and privacy obligations.

---

## 16. Glossary

| Term | Meaning |
|---|---|
| Adapter | Small trainable module added to a frozen model |
| AdamW | Adam optimizer with decoupled weight decay |
| Alignment | Making behavior consistent with intended values and policy |
| Attention mask | Marks real tokens versus padding |
| Backdoor | Hidden trigger-activated behavior planted via training |
| BF16 | 16-bit float with FP32-like range |
| Catastrophic forgetting | Loss of earlier capabilities after new training |
| Chat template | Serialization of role-tagged turns into tokens |
| Continued pretraining | More next-token training on domain text |
| Contamination | Evaluation data present in training data |
| Cross-entropy | Loss measuring probability assigned to the true token |
| DPO | Direct preference optimization from chosen/rejected pairs |
| Effective batch size | Micro-batch x accumulation x devices |
| EOS | End-of-sequence token |
| Gradient accumulation | Summing gradients over micro-batches before updating |
| Gradient clipping | Capping gradient norm for stability |
| Instruction tuning | SFT on diverse instruction-response data |
| KL penalty | Regularizer keeping a policy near a reference model |
| KV cache | Stored attention keys and values for fast decoding |
| Label masking | Excluding tokens from the loss |
| LoRA | Low-rank adaptation of weight matrices |
| Membership inference | Testing whether a record was in the training set |
| Model registry | Versioned catalog of artifacts, lineage, and stage |
| NF4 | 4-bit NormalFloat format used in QLoRA |
| Perplexity | $\exp$ of the cross-entropy loss |
| PEFT | Parameter-efficient fine-tuning |
| Poisoning | Corrupting training data to change behavior |
| QLoRA | LoRA on a 4-bit quantized base model |
| Rank ($r$) | Inner dimension of LoRA factors |
| RLHF | Reinforcement learning from human feedback |
| SFT | Supervised fine-tuning |
| Teacher forcing | Feeding true previous tokens during training |
| Warmup | Gradual initial learning-rate increase |

---

## 17. Learning Progression

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'fontFamily': 'Arial, Helvetica, sans-serif',
    'fontSize': '16px',
    'primaryColor': '#e2e8f0',
    'primaryTextColor': '#0f172a',
    'primaryBorderColor': '#334155',
    'lineColor': '#94a3b8',
    'textColor': '#0f172a',
    'edgeLabelBackground': '#ffffff'
  },
  'flowchart': { 'nodeSpacing': 40, 'rankSpacing': 55, 'padding': 25, 'htmlLabels': true }
}}%%
flowchart TB
    classDef a fill:#bfdbfe,stroke:#1e3a8a,stroke-width:3px,color:#0f172a
    classDef b fill:#bbf7d0,stroke:#14532d,stroke-width:3px,color:#0f172a
    classDef c fill:#fde68a,stroke:#78350f,stroke-width:3px,color:#0f172a
    classDef d fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#0f172a
    classDef e fill:#ddd6fe,stroke:#4c1d95,stroke-width:3px,color:#0f172a

    S1["<b>1. FOUNDATIONS</b><br/>Sections 2-3<br/>what, when, which method"]:::a
    S2["<b>2. MATHEMATICS</b><br/>Section 4<br/>loss, gradients, LoRA, precision"]:::b
    S3["<b>3. DATA and TOKENS</b><br/>Sections 5-6<br/>quality, templates, masking"]:::c
    S4["<b>4. TRAINING DYNAMICS</b><br/>Sections 7-8<br/>optimizers, schedules, model choice"]:::d
    S5["<b>5. EVALUATION</b><br/>Sections 9-10<br/>metrics, judges, failure diagnosis"]:::e
    S6["<b>6. SYSTEMS</b><br/>Section 11<br/>platform architecture"]:::a
    S7["<b>7. SECURITY and SAFETY</b><br/>Sections 12-13<br/>threat model, alignment"]:::b
    S8["<b>8. OPERATIONS</b><br/>Sections 14-15<br/>deploy, monitor, lifecycle"]:::c

    S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8
```

If you are short on time, the **minimum viable path** is: Sections 2, 5, 6, 9, then 12. Those carry the highest ratio of engineering judgment to reading time.

---

## 18. Self-Check

You are ready to move on if you can answer these without scrolling back:

- [ ] When should you choose RAG over fine-tuning, and why does fine-tuning often fail to inject facts?
- [ ] Why is the LoRA matrix $B$ initialized to zero, and what does $\alpha/r$ control?
- [ ] Roughly why does full fine-tuning need about 16 bytes per parameter, and where do QLoRA's savings come from?
- [ ] Why do we mask system and user tokens, and what happens if EOS is missing?
- [ ] Why can two models with identical training loss differ completely in quality?
- [ ] A toxicity filter shows 97 percent accuracy. What else must you check, and why?
- [ ] Name three biases of LLM-as-a-judge and one mitigation for each.
- [ ] Why does a backdoored model pass normal evaluation?
- [ ] In the Mallory example, which two controls break the chain, and why is least privilege more reliable than detection alone?
- [ ] Why can fine-tuning on harmless data weaken safety?
- [ ] What is the advantage of multi-adapter serving, and what risks remain?
- [ ] When should you retrain instead of updating RAG or the prompt?

<details>
<summary>Answer key</summary>

- Choose RAG when the problem is missing or changing **knowledge**. Fine-tuning shapes behavior; teaching new facts is unreliable and can increase hallucination when the model is pushed to assert things it never learned.
- Zero-initialized $B$ makes $BA=0$, so training starts exactly at the base model. $\alpha/r$ scales the update magnitude (effective step size).
- Per parameter: BF16 weights (2) + BF16 gradients (2) + FP32 master weights (4) + two FP32 Adam moments (8) = 16 bytes. QLoRA stores the frozen base in 4 bits and trains only tiny adapters, removing most gradient and optimizer memory.
- Masking keeps loss on the behavior we want (assistant replies), not on imitating prompts. Without EOS in training, the model does not learn to stop.
- Training loss measures fit to the training set; one model may generalize while the other memorized. Only held-out behavioral evaluation distinguishes them.
- Check precision, recall, and F1 per class. With imbalanced classes, accuracy hides poor precision or recall (here precision is about 67 percent and recall 80 percent).
- Position bias (randomize and swap order), verbosity bias (length-controlled comparison), self-preference (use a different judge family). Always calibrate against human labels.
- The trigger rarely appears in standard test sets, so behavior looks normal on them. The malicious behavior activates only on the trigger.
- Provenance and review of training data (plus trigger-probing evals), and least privilege on the deployed model's tools. Detection of poisoning is incomplete, but least privilege makes a successful trigger achieve little.
- Fine-tuning moves weights without explicitly preserving refusal behavior, so safety training can erode as a side effect. Re-run safety evals after every run and mix safety data in.
- One base model in memory with tiny adapters swapped per request is cheap and flexible. Remaining risks: shared GPU memory and batching leakage, adapter integrity, routing errors, and per-adapter evaluation burden.
- Retrain when evidence shows broad drift, a new required behavior, degraded measured quality, or a better base model. Use RAG updates for stale facts and prompt or guardrail fixes for single behaviors.

</details>

---

## 19. Summary and Next Steps

| Layer | Core idea | Remember |
|---|---|---|
| **Fundamentals** | Fine-tuning changes behavior, not a fact database | Escalate: prompt, then RAG, then PEFT, then full tuning |
| **Math** | Cross-entropy, gradients, low-rank updates, precision | LoRA = frozen $W_0$ + trainable $\frac{\alpha}{r}BA$ |
| **Data** | The model becomes its dataset | Quality, consistency, and split hygiene beat size |
| **Tokens** | Templates and masks define what is learned | Inspect tokenized samples before every run |
| **Training** | Learning rate is the most sensitive knob | Stop on validation behavior, not training loss |
| **Evaluation** | Loss is a proxy | Layered, private, regression-aware, reproducible |
| **Systems** | A CI/CD pipeline with a probabilistic build | Immutable, versioned, idempotent, isolated |
| **Security** | The pipeline is a supply chain | Provenance, signing, least privilege, security evals |
| **Safety** | Behavior is statistical | Re-evaluate after every tuning; safety is a system property |
| **Operations** | Deployment starts evaluation | Canary, rollback, drift monitoring, evidence-based retraining |

**Four questions to ask about every fine-tuning project:**

1. **Should we change the weights at all?** (Section 2.4)
2. **Is our data correct, consistent, and safe to learn from?** (Sections 5 and 12)
3. **How will we prove it improved and nothing else broke?** (Sections 9 and 13)
4. **Who can reproduce, audit, deploy, and roll it back?** (Sections 11, 14, and 15)

**What is next:** carry this mental model into the hands-on modules and labs, where you will apply the same decisions (method, data, evaluation, release gate) to real pipelines.

---

## References

**Methods and training**
- Hu et al., [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685)
- Aghajanyan et al., [Intrinsic Dimensionality Explains the Effectiveness of Language Model Fine-Tuning](https://arxiv.org/abs/2012.13255)
- Dettmers et al., [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314)
- Houlsby et al., [Parameter-Efficient Transfer Learning for NLP (Adapters)](https://arxiv.org/abs/1902.00751)
- Li and Liang, [Prefix-Tuning](https://arxiv.org/abs/2101.00190); Lester et al., [Prompt Tuning](https://arxiv.org/abs/2104.08691)
- Ouyang et al., [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155)
- Rafailov et al., [Direct Preference Optimization](https://arxiv.org/abs/2305.18290)
- Loshchilov and Hutter, [Decoupled Weight Decay Regularization (AdamW)](https://arxiv.org/abs/1711.05101)
- Biderman et al., [LoRA Learns Less and Forgets Less](https://arxiv.org/abs/2405.09673)
- Kirkpatrick et al., [Overcoming catastrophic forgetting in neural networks](https://arxiv.org/abs/1612.00796)
- Rajbhandari et al., [ZeRO: Memory Optimizations Toward Training Trillion Parameter Models](https://arxiv.org/abs/1910.02054)

**Data and evaluation**
- Zhou et al., [LIMA: Less Is More for Alignment](https://arxiv.org/abs/2305.11206)
- Lee et al., [Deduplicating Training Data Makes Language Models Better](https://arxiv.org/abs/2107.06499)
- Shumailov et al., [The Curse of Recursion: Training on Generated Data Makes Models Forget](https://arxiv.org/abs/2305.17493)
- Ovadia et al., [Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs](https://arxiv.org/abs/2312.05934)
- Gekhman et al., [Does Fine-Tuning LLMs on New Knowledge Encourage Hallucinations?](https://arxiv.org/abs/2405.05904)
- Zheng et al., [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685)

**Deployment**
- Kwon et al., [Efficient Memory Management for LLM Serving with PagedAttention (vLLM)](https://arxiv.org/abs/2309.06180)
- Sheng et al., [S-LoRA: Serving Thousands of Concurrent LoRA Adapters](https://arxiv.org/abs/2311.03285)
- Wortsman et al., [Model soups](https://arxiv.org/abs/2203.05482); Ilharco et al., [Editing Models with Task Arithmetic](https://arxiv.org/abs/2212.04089); Yadav et al., [TIES-Merging](https://arxiv.org/abs/2306.01708)

**Security and safety**
- Gu et al., [BadNets: Identifying Vulnerabilities in the Machine Learning Model Supply Chain](https://arxiv.org/abs/1708.06733)
- Hubinger et al., [Sleeper Agents](https://arxiv.org/abs/2401.05566)
- Carlini et al., [Poisoning Web-Scale Training Datasets is Practical](https://arxiv.org/abs/2302.10149)
- Carlini et al., [Extracting Training Data from Large Language Models](https://arxiv.org/abs/2012.07805)
- Nasr et al., [Scalable Extraction of Training Data from (Production) Language Models](https://arxiv.org/abs/2311.17035)
- Shokri et al., [Membership Inference Attacks Against Machine Learning Models](https://arxiv.org/abs/1610.05820)
- Abadi et al., [Deep Learning with Differential Privacy](https://arxiv.org/abs/1607.00133)
- Qi et al., [Fine-tuning Aligned Language Models Compromises Safety, Even When Users Do Not Intend To](https://arxiv.org/abs/2310.03693)
- Yang et al., [Shadow Alignment: The Ease of Subverting Safely-Aligned Language Models](https://arxiv.org/abs/2310.02949)
- Betley et al., [Emergent Misalignment](https://arxiv.org/abs/2502.17424)
- Greshake et al., [Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection](https://arxiv.org/abs/2302.12173)
- Zou et al., [Universal and Transferable Adversarial Attacks on Aligned Language Models](https://arxiv.org/abs/2307.15043)

**Frameworks and supply-chain tooling**
- [OWASP GenAI Security Project (LLM Top 10)](https://genai.owasp.org)
- [MITRE ATLAS](https://atlas.mitre.org)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- <span id="references-slsa"></span>[SLSA: Supply-chain Levels for Software Artifacts](https://slsa.dev) (referenced as "SLSA")
- [Sigstore](https://www.sigstore.dev) (referenced as "Sigstore")
- [safetensors](https://github.com/huggingface/safetensors): a weight format designed not to execute code on load

**Previous module:** [Module 01: AI Threat Modeling](../01_ai_threat_modeling/README.md)