# 35 · PyTorch Beast Mode: From Computational Foundations to Intelligence at Scale

> **Module 35 of [ai-zero-to-hero](https://github.com/Sheharyar-Sarmad/ai-zero-to-hero)**
> An advanced-beginner to intermediate **PyTorch engineering** course for people who already understand Deep Learning.

This module is not about *what* a neural network is. It is about how to **build, debug, speed up, scale and ship** one in PyTorch.

**How to read each topic:** concept → what happens internally → code → common mistakes → exercise.

---

## Table of Contents

### [1. Why this module exists](#1-why-this-module-exists)
- Where I'm starting from
- Why a second framework?
- What changes when you come from Keras
- What this module is about

### [2. Who this course is for](#2-who-this-course-is-for)
- Prerequisites: Python, NumPy, linear algebra, calculus, Deep Learning basics
- Self-check: can you explain backpropagation, loss functions and overfitting?
- What this course does **not** cover

### [3. What is PyTorch?](#3-what-is-pytorch)
- History: from Torch to PyTorch
- Define-by-run (dynamic graphs) and why it makes debugging easier
- The ecosystem: `torchvision`, `torchaudio`, Hugging Face, Lightning

### [4. PyTorch vs TensorFlow vs Keras](#4-pytorch-vs-tensorflow-vs-keras)
- Eager execution vs graph compilation
- Keras as a high-level API with multiple backends
- Trade-offs in research, production, mobile and TPU work
- The same model written in each

### [5. PyTorch internals and core architecture](#5-pytorch-internals-and-core-architecture)
- The layers: Python API, C++ core (`ATen`, `c10`), backends
- Tensor vs storage: shape, stride, offset
- The dispatcher: how one operation reaches the right kernel
- The autograd engine
- The compiler stack: TorchDynamo, AOTAutograd, TorchInductor

### [6. Hardware foundations: CPU, GPU, TPU, NPU](#6-hardware-foundations-cpu-gpu-tpu-npu)
- Latency vs throughput, and why matrix multiplication suits accelerators
- Memory hierarchy and bandwidth bottlenecks
- CUDA, ROCm, Apple MPS, TorchTPU and PyTorch/XLA for TPUs
- NPUs and on-device inference
- Estimating memory: parameters, gradients, optimizer state, activations

### [7. Environment: Google Colab](#7-environment-google-colab)
- Selecting a runtime and verifying the device
- Writing device-agnostic code
- Saving work to Drive and resuming after disconnects
- Seeds, versions and reproducibility

---

### [8. Curriculum](#8-curriculum)

#### [01 · PyTorch Fundamentals](#01-pytorch-fundamentals)
- Tensor creation, `dtype`, `device`
- Indexing, reshaping, `view` vs `reshape`, contiguity
- Broadcasting rules
- Matrix operations and `einsum`
- In-place operations and memory sharing
- NumPy interoperability
- **Checkpoint:** implement linear regression using tensors only

#### [02 · Automatic Differentiation — Autograd](#02-automatic-differentiation--autograd)
- Computational graphs, leaf tensors, `grad_fn`
- `backward()` and vector-Jacobian products
- Gradient accumulation and zeroing
- `detach`, `no_grad`, `inference_mode`
- Custom `autograd.Function` and `gradcheck`
- **Checkpoint:** write a custom ReLU and verify its gradient

#### [03 · Neural Network Construction](#03-neural-network-construction-with-pytorch)
- `nn.Module`, parameters, buffers, `state_dict`
- `Sequential`, `ModuleList`, `ModuleDict`
- Layers, activations, normalization, dropout
- Weight initialization
- Forward hooks and shape debugging
- **Checkpoint:** build a configurable MLP with residual connections

#### [04 · Data Pipeline and Dataset Engineering](#04-data-pipeline-and-dataset-engineering)
- Map-style and iterable datasets
- `DataLoader`: batching, shuffling, workers, pinned memory
- Samplers and class imbalance
- Custom `collate_fn` for variable-length data
- Transforms, augmentation and data leakage
- **Checkpoint:** find and fix a slow input pipeline

#### [05 · Training Neural Networks](#05-training-neural-networks)
- The training and validation loop; `train()` vs `eval()`
- Loss functions and the inputs they expect
- SGD, Adam, AdamW and parameter groups
- Learning-rate schedules and warmup
- Gradient clipping, early stopping, checkpointing
- Experiment tracking with TensorBoard
- Debugging: overfit one batch, trace NaNs, inspect gradient norms
- **Checkpoint:** write a reusable, resumable trainer

#### [06 · Computer Vision — Deep Practical Track](#06-computer-vision-with-pytorch--deep-practical-track)
- Convolution arithmetic and receptive fields
- CNNs from scratch, then ResNet blocks
- Transfer learning: freezing and fine-tuning
- Augmentation strategies
- Object detection and segmentation
- Vision Transformers
- Error analysis: confusion matrix, per-class metrics, Grad-CAM
- **Checkpoint:** compare a scratch CNN with a fine-tuned model

#### [07 · NLP and Transformers](#07-nlp-and-transformers-with-pytorch)
- A focused introduction to how PyTorch powers NLP
- Tokenized text as tensors: padding and masks
- `nn.Embedding`
- `nn.MultiheadAttention` and `nn.TransformerEncoder`
- Loading and running a pretrained Transformer
- **Checkpoint:** trace tensor shapes through a Transformer encoder

#### [08 · Advanced PyTorch](#08-advanced-pytorch)
- Profiling first: `torch.profiler`
- Mixed precision with `torch.amp`
- `torch.compile` and graph breaks
- Gradient checkpointing
- Memory debugging
- `torch.func`: `grad`, `vmap`
- Custom C++ and CUDA extensions (overview)
- **Checkpoint:** speed up a model and report before/after measurements

#### [09 · Distributed Training](#09-distributed-training)
- Data, tensor, pipeline and model parallelism
- Process groups, rank, world size
- `DistributedDataParallel` and `torchrun`
- `DistributedSampler`
- Fully Sharded Data Parallel (FSDP)
- Fault tolerance and distributed checkpoints
- **Checkpoint:** convert a single-GPU script to DDP (needs two or more GPUs for a real speed test)

#### [10 · Saving, Inference and Deployment](#10-model-saving-inference-and-deployment)
- `state_dict` vs full checkpoints; safe loading
- Inference mode and batching
- `torch.export` and ONNX; TorchScript as legacy
- Quantization and pruning
- Serving with FastAPI and Docker
- Monitoring latency, throughput and drift
- **Checkpoint:** serve a model behind an API and benchmark it

---

### [9. Practical projects](#9-practical-projects)

| Level | Project | Skills tested | Modules |
|---|---|---|---|
| Starter | Tabular predictor | Tensors, training loop | 01–05 |
| Core | Image classifier | Data pipeline, transfer learning | 04–06 |
| Core | Text classifier with a pretrained Transformer | Masks, embeddings, inference | 07 |
| Advanced | Training optimization study | Profiling, AMP, compile | 08–09 |
| Capstone | End-to-end deployed model | Data to monitored API | 01–10 |

### [10. Final course outcome](#10-final-course-outcome)
- Write a training pipeline from an empty file
- Implement a paper's core architecture
- Diagnose shape, gradient, memory and speed problems
- Decide when to scale and when to optimize first
- Export, serve and benchmark a model

### [11. Resources](#11-resources)
- Official PyTorch documentation and tutorials
- Books, courses and papers, grouped by module
- Debugging cheat sheet and glossary

---

## 1. Why this module exists

If you're getting into AI, you'll hear this question constantly:

> **"Should I learn TensorFlow or PyTorch?"**

My answer: **both**.

### Where I'm starting from

I've already worked through:

| Area | Tools |
|---|---|
| Machine Learning | Scikit-learn |
| Deep Learning | TensorFlow and Keras |
| Generative AI | LangChain |
| Agentic AI | LangGraph |

So this is not my first contact with neural networks. The ideas carry over. What changes is how much of the machinery you handle yourself.

### Why a second framework?

TensorFlow/Keras and PyTorch are both major frameworks in the deep learning ecosystem. Real teams inherit codebases, pretrained models, and pipelines built in one or the other (sometimes both). If I only know one, I limit how easily I can:

- **Read** someone else's model and training code
- **Debug** a shape mismatch, a `NaN` loss or a slow input pipeline
- **Contribute** to a project without rewriting it first

I'm **not** claiming every company uses both frameworks, or that knowing both gets you a job. The claim is smaller and more honest: *being comfortable in both makes you more adaptable*, and that's worth the effort.

### What changes when you come from Keras

This compares the usual Keras workflow with plain PyTorch.

| Task | Keras | PyTorch |
|---|---|---|
| Define a model | `Sequential`, Functional or subclassing | `nn.Sequential` or subclass `nn.Module` |
| Train | `model.fit()` | Your own loop |
| Gradients | Handled inside `fit()` | `loss.backward()` |
| Weight updates | Handled inside `fit()` | `optimizer.step()` |
| Device placement | Largely automatic | You move the model and data with `.to(device)` |
| Train vs evaluate | Handled by `fit()` and `evaluate()` | You call `model.train()` and `model.eval()` |

Writing these steps yourself takes more code. In return, you can inspect and change each one.

The core of a PyTorch training loop looks like this (`model`, `loader`, `loss_fn`, `optimizer` and `device` are defined beforehand):

```python
model.train()
for inputs, targets in loader:
    inputs, targets = inputs.to(device), targets.to(device)

    optimizer.zero_grad()              # clear old gradients
    outputs = model(inputs)            # forward pass
    loss = loss_fn(outputs, targets)   # measure error
    loss.backward()                    # compute gradients
    optimizer.step()                   # update weights
```

By the end of this module, you should be able to explain every line, and what breaks if you remove it.

### What this module is about

This module is about **PyTorch itself**: tensors, autograd, `nn.Module`, data pipelines, training loops, GPU execution, performance, distributed training, and deployment. It is **not** a course that teaches AI from scratch.

> **Scope reminder.** Computer Vision is the *only* domain we implement deeply from scratch. NLP/Transformers get a focused "how PyTorch powers this" introduction. Everything else is framework engineering.

---

## 2. Who this course is for

This is **not a beginner AI course**. You should already understand the following *conceptually* before starting:

| Area | You should be comfortable with | Where it shows up in PyTorch |
|---|---|---|
| AI / ML | AI fundamentals, ML concepts, train/validation/test splits | Data splits, evaluation loops |
| Deep Learning | Neural network architecture, forward propagation, backpropagation | `nn.Module`, `forward`, `backward()` |
| Optimization | Loss functions, gradient descent and its variants | `torch.nn` losses, `torch.optim` |
| Generalization | Overfitting, underfitting, regularization | Dropout, weight decay, early stopping |
| Math | Linear algebra, calculus (chain rule), probability for DL | Tensor shapes, gradients, softmax outputs |
| Python | Functions, classes, OOP; decorators and context managers help | `class Net(nn.Module)`, `with torch.no_grad():` |
| Numerics | NumPy arrays and tensor concepts | Indexing, broadcasting, `dtype` |
| Language models | Basic NLP, language-model and GenAI/LLM ideas | The NLP and Transformers module |

### Self-check

Answer these without looking anything up:

1. A layer maps 128 features to 10 classes. How many parameters does it have, with bias?
2. Why does backpropagation need the chain rule?
3. Training loss falls while validation loss rises. What is happening?
4. A `(32, 128)` matrix multiplies a `(128, 10)` matrix. What is the output shape?
5. What happens if the learning rate is far too high?

<details>
<summary>Answers</summary>

1. 128 × 10 weights + 10 biases = **1,290**.
2. A network is a composition of functions, so the gradient of the loss with respect to an early weight is a product of local derivatives.
3. Overfitting.
4. `(32, 10)`.
5. The loss tends to oscillate or diverge, sometimes ending in `NaN`.

</details>

We will *implement and explore* selected concepts in PyTorch, but we won't re-teach what backprop is. If something above feels unfamiliar, pause and review it first. This module will still be here.

### What this course is not

- **Not a complete AI curriculum.** Classical ML and agent frameworks are outside this module.
- **Not a theory course.** Math appears when it explains framework behavior.
- **Not a job guarantee.** PyTorch is one important tool, and it alone doesn't make you an AI engineer.

---

## 3. What is PyTorch?

**PyTorch** is an open-source machine learning framework built around three things:

1. A **tensor library** (`torch.Tensor`) with accelerator support. Think NumPy arrays that can live on a GPU.
2. An **automatic differentiation engine** (`autograd`) that records operations and computes gradients.
3. A **neural network toolkit** (`torch.nn`, `torch.optim`, `torch.utils.data`) for building and training models.

All three in one small example:

```python
import torch

x = torch.tensor(2.0, requires_grad=True)   # tensor
y = x**2 + 3 * x                            # operations are recorded
y.backward()                                # autograd computes dy/dx
print(x.grad)                               # tensor(7.)  because 2x + 3 = 7
```

### A short history

| When | Milestone |
|---|---|
| Before PyTorch | **Torch**, a scientific computing library scripted in Lua |
| Early 2017 | Facebook's AI research lab releases **PyTorch** publicly |
| 2018 | PyTorch 1.0, bringing in work from Caffe2 |
| 2022 | Governance moves to the **PyTorch Foundation**, under the Linux Foundation |
| 2023 | PyTorch 2.0 introduces `torch.compile` |

### Why it exists and what it solves

| Training deep models needs | PyTorch's answer |
|---|---|
| Fast numerical computation on specialized hardware | Tensor operations backed by native kernels |
| Gradients of arbitrary computations | `autograd` |
| A flexible way to describe models | Ordinary Python classes and functions |

PyTorch's design bet was that models should be written as **ordinary Python code**. You use `if`, `for`, `print` and a debugger, and the gradient graph is built while your code runs. This *define-by-run* style is a big reason researchers adopted it. When something breaks, you can stop on that line and inspect real values.

### Where it's used

Research (papers, prototypes), industry training pipelines, computer vision, NLP, speech, recommendation and generative models. Many open-source model repositories publish PyTorch implementations, which is a practical reason to be fluent in it.

### Relationships worth understanding

| Relationship | What to know |
|---|---|
| **Python** | The primary API is Python. Heavy computation runs in compiled native code underneath. |
| **NumPy** | Tensors and arrays are conceptually similar. `torch.from_numpy()` and `.numpy()` convert between them, and on CPU they **share memory**. |
| **CUDA** | NVIDIA's GPU computing platform. CUDA builds of PyTorch call libraries such as cuBLAS and cuDNN. |
| **Hugging Face** | `transformers`, `datasets` and `accelerate` are separate libraries. PyTorch Transformers models are `nn.Module`s, so your skills transfer directly. |

Shared memory is convenient and also a common source of bugs:

```python
import numpy as np
import torch

a = np.zeros(3)
t = torch.from_numpy(a)   # no copy
a[0] = 5
print(t)                  # the first element of t is now 5 as well
safe = torch.tensor(a)    # torch.tensor() always copies
```

### The wider ecosystem

| Library | Role |
|---|---|
| `torchvision` | Vision datasets, transforms and models |
| `torchaudio` | Audio processing |
| Lightning | Structures and automates training loops |
| Accelerate | Runs the same loop across different hardware setups |

---

## 4. PyTorch vs TensorFlow vs Keras

First, correct the mental model:

- **PyTorch** is a framework with its own tensors, autograd, neural network library, optimizers and data utilities.
- **TensorFlow** is a broader framework and ecosystem: tensors, automatic differentiation, graph compilation, serving and mobile tooling.
- **Keras** is a **high-level API** for building and training models. Keras 3 is multi-backend and runs on TensorFlow, JAX or PyTorch. It is not a competing framework in the same sense.

So the useful comparison is *PyTorch's workflow* against *the TensorFlow + Keras workflow*.

| Aspect | PyTorch | TensorFlow (+ Keras) |
|---|---|---|
| **Programming experience** | Pythonic and imperative; you write the forward logic | Keras gives high-level APIs; TensorFlow offers lower-level control |
| **Model development** | Subclass `nn.Module`, define `forward` | `Sequential`, Functional API or subclassed `keras.Model` |
| **Training workflow** | Usually an explicit loop; Lightning and Accelerate can wrap it | `compile()` + `fit()` by default; custom loops are possible |
| **Execution** | Eager by default; `torch.compile` optionally optimizes | Eager by default; `tf.function` builds graphs |
| **Ecosystem** | Hugging Face, torchvision, Lightning, many research repos | TFX, KerasHub, TensorBoard |
| **Server deployment** | `torch.export`, ONNX, custom APIs such as FastAPI | SavedModel, TF Serving |
| **Mobile and browser** | ExecuTorch for mobile and edge | LiteRT (formerly TensorFlow Lite), TensorFlow.js |
| **TPU** | TorchTPU or PyTorch/XLA | Established TensorFlow support |

> **Older tutorials.** TorchScript is deprecated in favor of `torch.export`, and TorchServe is in limited maintenance. Don't start new work on either.

### Eager execution vs graph compilation

| | Eager | Compiled graph |
|---|---|---|
| How it runs | One operation at a time | The framework captures operations and optimizes them together |
| Strength | Easy to debug | Can be much faster |
| Cost | Per-operation overhead | Compile time; some Python code can't be captured |

### The same model in each

A classifier with 784 inputs, one hidden layer and 10 classes.

**Keras**

```python
import keras
from keras import layers

model = keras.Sequential([
    keras.Input(shape=(784,)),
    layers.Dense(128, activation="relu"),
    layers.Dense(10),
])
model.compile(
    optimizer="adam",
    loss=keras.losses.SparseCategoricalCrossentropy(from_logits=True),
)
model.fit(x_train, y_train, batch_size=32, epochs=5)
```

**PyTorch**

```python
import torch
from torch import nn

model = nn.Sequential(
    nn.Linear(784, 128),
    nn.ReLU(),
    nn.Linear(128, 10),
)
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
loss_fn = nn.CrossEntropyLoss()          # expects raw logits

for epoch in range(5):
    for x, y in train_loader:
        optimizer.zero_grad()
        loss = loss_fn(model(x), y)
        loss.backward()
        optimizer.step()
```

**TensorFlow custom loop** (reusing the Keras `model` from the first example)

```python
import tensorflow as tf

optimizer = tf.keras.optimizers.Adam()
loss_fn = tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True)

for x, y in train_dataset:
    with tf.GradientTape() as tape:
        loss = loss_fn(y, model(x, training=True))
    grads = tape.gradient(loss, model.trainable_variables)
    optimizer.apply_gradients(zip(grads, model.trainable_variables))
```

Watch the argument order: Keras losses take `(y_true, y_pred)`, while PyTorch losses take `(input, target)`.

**Caveat:** these are tendencies, not rules. Both have narrowed the gap, and ecosystem strengths shift over time. Neither is universally better; the right choice depends on your team, models and deployment targets.

**The biggest practical difference for a Keras user:** there is no built-in `fit()`. You write the training loop. It feels like more work for a day, and then you understand what Keras was doing for you.

---

## 5. PyTorch internals and core architecture

### 5.1 The layers

```mermaid
flowchart TD
    A["Your Python code<br/>models, training loops"] --> B["Python APIs<br/>torch.nn, torch.optim, torch.utils.data"]
    B --> C["torch.Tensor front-end"]
    C --> D["Python/C++ bindings"]
    D --> G["Dispatcher"]
    G --> F["Autograd layer<br/>records the graph if needed"]
    F --> E["ATen operators"]
    E --> H1["CPU kernels"]
    E --> H2["CUDA kernels, cuBLAS, cuDNN"]
    E --> H3["Other backends such as MPS and XPU"]
```

This is a **conceptual simplification**. The principle: *Python is the interface; C++ and device libraries do the heavy lifting.*

- **`c10`** holds core types, such as the basic tensor and device abstractions.
- **ATen** is the C++ tensor and operator library.
- **`torch/csrc`** contains the Python bindings and the autograd engine.

### 5.2 Core components

| Component | What it is |
|---|---|
| `torch` | Top-level namespace: tensor creation, math, device utilities, `torch.save` and `torch.load` |
| `torch.Tensor` | Multi-dimensional array with a dtype, shape, device and optional gradient tracking |
| `torch.nn` | Layers, losses and containers |
| `torch.nn.Module` | Base class for models and layers: tracks parameters, buffers and submodules |
| `torch.nn.functional` | Function versions of operations (`F.relu`, `F.cross_entropy`, `F.conv2d`) |
| `torch.optim` | Optimizers and learning-rate schedulers |
| `torch.utils.data` | `Dataset`, `DataLoader` and samplers |
| `torch.autograd` | Automatic differentiation |

### 5.3 Tensor anatomy: storage, shape, stride, offset

A tensor is a block of memory (its **storage**) plus metadata describing how to read it. Several tensors can share one storage.

For a 2D tensor, element `[i, j]` is found at:

```text
position = offset + i * stride[0] + j * stride[1]
```

```python
import torch

x = torch.arange(12).reshape(3, 4)
print(x.shape)       # torch.Size([3, 4])
print(x.stride())    # (4, 1): 4 elements to the next row, 1 to the next column

t = x.t()            # transpose: no data copy, only metadata changes
print(t.shape, t.stride())   # torch.Size([4, 3]) (1, 4)
print(t.is_contiguous())     # False
print(x.untyped_storage().data_ptr() == t.untyped_storage().data_ptr())  # True

row = x[1]
print(row.storage_offset())  # 4: this view starts at the fifth element

row[0] = 100
print(x[1, 0])       # tensor(100): changing the view changed the original
```

| Operation | Copies data? |
|---|---|
| Basic slicing, `view`, `transpose`, `permute` | No |
| `reshape` | Only when a view is impossible |
| `clone` | Yes |
| Indexing with a list or boolean mask | Yes |

`t.view(-1)` raises an error here because the layout is incompatible. `t.reshape(-1)` or `t.contiguous().view(-1)` works.

### 5.4 Dynamic graphs and eager execution

Each line runs immediately and returns a real tensor. If an input has `requires_grad=True`, autograd records a node for the operation *as it runs*. The graph is rebuilt on every forward pass, hence **dynamic computation graph**. That's why Python control flow works:

```python
def f(x: torch.Tensor) -> torch.Tensor:
    if x.sum() > 0:        # ordinary Python branching
        return x * 2
    return x ** 2
```

### 5.5 The autograd engine

- A **leaf tensor** is one you created, such as a model weight.
- A result of a tracked operation has a **`grad_fn`** that knows how to compute its local gradient.
- `loss.backward()` walks the graph from the loss back to the leaves, applying the chain rule.
- Gradients **accumulate** in `.grad`, which is why training loops clear them.
- By default the graph's saved values are freed after `backward()`.

```python
w = torch.tensor(3.0, requires_grad=True)
loss = (w * 2 - 4) ** 2
print(w.is_leaf, loss.grad_fn)   # True <PowBackward0 ...>
loss.backward()
print(w.grad)                    # tensor(8.)  = 2 * (6 - 4) * 2
```

### 5.6 How a Python operation becomes computation

```mermaid
sequenceDiagram
    participant Py as Python
    participant Bind as Binding
    participant Disp as Dispatcher
    participant AG as Autograd
    participant K as Kernel
    Py->>Bind: y = a @ b
    Bind->>Disp: operator and tensors
    Disp->>AG: gradient needed, so record grad_fn
    AG->>Disp: redispatch
    Disp->>K: pick kernel by device and dtype
    K-->>Py: result tensor
```

The **dispatcher** is what lets one line of code work on different devices and with features such as autograd and mixed precision.

On CUDA, kernel launches are **asynchronous**: Python can move on while the GPU is still working. Timing GPU code without `torch.cuda.synchronize()` is therefore misleading.

### 5.7 The compiler stack

`model = torch.compile(model)` adds an optional compile step:

| Piece | Job |
|---|---|
| **TorchDynamo** | Captures graphs from your Python code |
| **AOTAutograd** | Traces the backward pass ahead of time |
| **TorchInductor** | Generates optimized code (Triton kernels on GPU) |

When Dynamo meets code it can't capture, it creates a **graph break**: that part runs in ordinary Python. The first calls are slower because of compilation, so measure speed after warmup.

> **Accuracy note.** These diagrams describe the architecture conceptually. For exact internals, read the official docs and the source (`aten/`, `c10/`, `torch/csrc/autograd/`).

---

## 6. Hardware foundations: CPU, GPU, TPU, NPU

| | **CPU** | **GPU** | **TPU** | **NPU** |
|---|---|---|---|---|
| **Design** | Few powerful, flexible cores | Many simpler cores, high memory bandwidth | Google's accelerator for matrix operations | Dedicated AI silicon, usually in phones, laptops and edge devices |
| **Strength** | General-purpose, branch-heavy logic | Massively parallel tensor math | High throughput at large scale | Power-efficient on-device inference |
| **Limits** | Limited parallelism for big tensor operations | Limited memory; data must be transferred | Tied to Google's hardware | Less flexible; vendor-specific tools |
| **Typical use** | Data loading, preprocessing, small models | Training and inference | Large-scale work in Google Cloud | On-device AI features |

### Latency vs throughput

- **Latency:** how long one task takes.
- **Throughput:** how many tasks finish per second.

A CPU is designed to finish individual tasks quickly. A GPU is designed to finish a huge number of similar tasks together. This is why a tiny model with batch size 1 can run faster on a CPU.

### Why GPUs fit deep learning

Neural networks are dominated by **matrix multiplications and convolutions**: very large numbers of independent multiply-adds. GPUs run thousands of threads in parallel and have high-bandwidth memory, which matches this workload. **GPU is our primary hardware throughout this course.**

### CUDA at a practical level

- **CUDA** is NVIDIA's platform and programming model for general computation on its GPUs. You rarely write CUDA yourself.
- **Parallel execution:** work is split into *threads* grouped into blocks, scheduled across the GPU's streaming multiprocessors. "CUDA cores" are arithmetic units inside them.
- **Tensor Cores:** specialized units for matrix math, present on newer NVIDIA GPUs including the T4. Mixed precision takes advantage of them.
- **GPU memory (VRAM):** separate from CPU RAM. A T4 has **16 GB**, slightly less of which is usable.
- **CPU to GPU transfer:** data usually moves over PCIe, which is much slower than on-GPU memory access.
- **Utilization:** a GPU sits idle if it isn't fed fast enough. Low utilization often points to the data pipeline.

```mermaid
flowchart LR
    D[(Disk)] --> R["CPU RAM<br/>DataLoader workers"]
    R -->|PCIe transfer| V["GPU VRAM"]
    V --> C["GPU compute<br/>CUDA cores, Tensor Cores"]
    C --> V
```

Avoid calling `.item()` or `.cpu()` on every step of a hot loop: each call makes the CPU wait for the GPU.

### Other backends

| Hardware | PyTorch route | Device name |
|---|---|---|
| NVIDIA GPU | CUDA | `cuda` |
| AMD GPU | ROCm builds | `cuda` (same API names) |
| Apple silicon GPU | Metal Performance Shaders | `mps` |
| Intel GPU | XPU backend | `xpu` |
| Google TPU | TorchTPU (open-sourced October 2026) or PyTorch/XLA | See the library's docs |
| NPU | Usually export the model, then use the vendor's runtime or ExecuTorch | Varies |

Device-agnostic code for the common cases:

```python
import torch

if torch.cuda.is_available():
    device = torch.device("cuda")
elif torch.backends.mps.is_available():
    device = torch.device("mps")
else:
    device = torch.device("cpu")
```

### Estimating memory

Parameter memory = number of parameters × bytes per parameter. `float32` uses 4 bytes; `float16` and `bfloat16` use 2.

**Example:** ResNet-50 has about 25.6 million parameters. Training in `float32` with Adam:

| Item | Approximate memory |
|---|---|
| Weights | 102 MB |
| Gradients | 102 MB |
| Adam state (two values per parameter) | 204 MB |
| **Subtotal** | **about 409 MB** |
| Activations | Extra; grows with batch size and image size |

So a small weights file does not mean training needs little memory. If you hit **out of memory**, try a smaller batch, smaller inputs, mixed precision or gradient checkpointing.

*(This is not a CUDA programming course. It is the mental model you need to reason about performance.)*

---
## 7. Environment: Google Colab

**Primary environment: Google Colab free tier, with an NVIDIA T4 GPU when available.**

**Why Colab for learning:** no setup, preinstalled PyTorch, free GPU access, easy notebook sharing and no local driver headaches.

**Be realistic:** the [Colab FAQ](https://research.google.com/colaboratory/faq.html) says free notebooks run for **at most 12 hours**, depending on availability and your usage. Idle runtimes time out, GPU types vary, and usage limits are not published. Plan for disconnection.

### 7.1 How a Colab runtime works

```mermaid
flowchart LR
    B["Your browser<br/>notebook editor"] --> VM["Temporary virtual machine"]
    VM --> G["GPU"]
    VM --> L["/content<br/>temporary disk"]
    VM --> D["Google Drive<br/>persistent"]
```

| Survives a runtime reset? | Item |
|---|---|
| Yes | The notebook itself (once saved), files in Drive |
| No | Variables, models in memory, `pip` installs, files elsewhere in `/content` |

### 7.2 Select a GPU runtime

`Runtime → Change runtime type → T4 GPU` (or whichever GPU is listed), then **Save**. Changing the runtime type resets your session, so do it first.

### 7.3 Verify PyTorch and CUDA

```python
import sys
import torch

print("Python:", sys.version.split()[0])
print("PyTorch:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())

if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))
    print("CUDA (build):", torch.version.cuda)
    print("cuDNN:", torch.backends.cudnn.version())
```

| Output | Meaning |
|---|---|
| `CUDA available: True` | PyTorch can use an NVIDIA GPU |
| `GPU: Tesla T4` | The assigned device |
| `CUDA (build): ...` | The CUDA version PyTorch was **built with**, not the driver's maximum |

**If CUDA is unavailable:**

1. Confirm the runtime type is a GPU.
2. Restart the runtime.
3. Run `!nvidia-smi`.
4. Check that you haven't replaced the preinstalled PyTorch with a CPU-only build.
5. Outside Colab, check for a CUDA build and a compatible NVIDIA driver.
6. As a last resort, continue on CPU with smaller experiments.

### 7.4 Inspect the GPU

```python
!nvidia-smi

if torch.cuda.is_available():
    props = torch.cuda.get_device_properties(0)
    print(props.name, f"{props.total_memory / 1e9:.1f} GB")
    print("Streaming multiprocessors:", props.multi_processor_count)
    print("Compute capability:", torch.cuda.get_device_capability(0))
    free, total = torch.cuda.mem_get_info()
    print(f"Free: {free / 1e9:.1f} of {total / 1e9:.1f} GB")
```

### 7.5 Device-agnostic code

```python
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

x = torch.randn(1024, 1024, device=device)    # create directly on the device
model = torch.nn.Linear(1024, 10).to(device)  # moves the module's parameters
out = model(x)                                # model and inputs on the same device
```

| Behavior | Detail |
|---|---|
| `tensor.to(device)` | Returns a tensor; you must assign it: `x = x.to(device)` |
| `module.to(device)` | Moves the module itself |
| Mixed devices | Operations between CPU and GPU tensors generally raise an error |

### 7.6 Monitor GPU memory

```python
def gpu_mem(tag: str = "") -> None:
    if torch.cuda.is_available():
        alloc = torch.cuda.memory_allocated() / 1e6
        reserved = torch.cuda.memory_reserved() / 1e6
        peak = torch.cuda.max_memory_allocated() / 1e6
        print(f"[{tag}] allocated={alloc:.0f}MB reserved={reserved:.0f}MB peak={peak:.0f}MB")

gpu_mem("start")
big = torch.randn(4096, 4096, device=device)   # about 67 MB in float32
gpu_mem("after allocation")
del big
gpu_mem("after del")
```

- **`allocated`:** memory held by live tensors.
- **`reserved`:** memory held by PyTorch's caching allocator, so `nvidia-smi` shows more than `allocated`.
- **`torch.cuda.empty_cache()`:** releases unused cached blocks. It does not free live tensors.
- **Per experiment:** call `torch.cuda.reset_peak_memory_stats()` before measuring.

**Out of memory?** Reduce batch size, use mixed precision, remove stored references (`total += loss.item()`, not `total += loss`), then restart the runtime if needed.

### 7.7 Time GPU code correctly

```python
import time

def timed(fn, repeats: int = 20, warmup: int = 3) -> float:
    for _ in range(warmup):
        fn()
    if torch.cuda.is_available():
        torch.cuda.synchronize()
    start = time.perf_counter()
    for _ in range(repeats):
        fn()
    if torch.cuda.is_available():
        torch.cuda.synchronize()
    return (time.perf_counter() - start) / repeats

a = torch.randn(2048, 2048, device=device)
print(f"{timed(lambda: a @ a) * 1000:.2f} ms")
```

### 7.8 Reproducibility

```python
import random
import numpy as np

def seed_everything(seed: int = 42) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)   # seeds CPU and CUDA generators
```

Seeds reduce randomness but don't guarantee identical results across PyTorch versions, hardware or all GPU operations. For stricter behavior, see `torch.use_deterministic_algorithms(True)`. Record your versions:

```python
!pip freeze > /content/requirements.txt
```

### 7.9 Save to Drive and resume

```python
import os
from google.colab import drive

drive.mount("/content/drive")
CKPT_DIR = "/content/drive/MyDrive/pytorch_checkpoints"
os.makedirs(CKPT_DIR, exist_ok=True)
CKPT = os.path.join(CKPT_DIR, "latest.pt")

def save_checkpoint(model, optimizer, epoch: int) -> None:
    tmp = CKPT + ".tmp"
    torch.save({
        "epoch": epoch,
        "model": model.state_dict(),
        "optimizer": optimizer.state_dict(),
        "rng": torch.get_rng_state(),
    }, tmp)
    os.replace(tmp, CKPT)   # avoids overwriting a good file with a partial one

def load_checkpoint(model, optimizer) -> int:
    if not os.path.exists(CKPT):
        return 0
    state = torch.load(CKPT, map_location="cpu", weights_only=True)
    model.load_state_dict(state["model"])
    optimizer.load_state_dict(state["optimizer"])
    torch.set_rng_state(state["rng"])
    return state["epoch"] + 1
```

If you use a scheduler or gradient scaler, save their `state_dict()` too.

**Speed tip:** reading thousands of small files from Drive is slow. Copy one archive to `/content` and extract it there.

> ✅ **Checkpoint:** verify the GPU, print memory before and after an allocation, train a tiny model for two epochs, restart the runtime, and resume from epoch three. You'll need to re-run your setup cells first.

---

## 8. Curriculum

```mermaid
flowchart TD
    A["01 Fundamentals"] --> B["02 Autograd"] --> C["03 Networks"]
    C --> D["04 Data"] --> E["05 Training"]
    E --> F["06 Computer Vision"]
    E --> G["07 NLP and Transformers"]
    F --> H["08 Advanced"]
    G --> H
    H --> I["09 Distributed"]
    H --> J["10 Deployment"]
```

**How to work through it**

1. Read the goal, then type the code yourself.
2. Predict every output and shape before running.
3. Break it on purpose and read the error.
4. Do the challenge without copying.
5. Move on only when you meet **Done when**.

---

### 01 PyTorch Fundamentals

**Goal:** manipulate tensors confidently.

**Topics:** creation, `dtype`, `device`, indexing, `view` and `reshape`, `permute`, broadcasting, `matmul`, `einsum`, in-place operations, NumPy interoperability.

```python
x = torch.randn(32, 3, 28, 28)                # (N, C, H, W)
flat = x.flatten(1)                           # (32, 2352)
mean = x.mean(dim=(0, 2, 3), keepdim=True)    # (1, 3, 1, 1)
centered = x - mean                           # broadcasting
scores = torch.einsum("nd,kd->nk", flat, torch.randn(10, 2352))   # (32, 10)
```

**Watch for:** silent broadcasting, such as `(N, 1) - (N,)` producing `(N, N)`; confusing `permute` with `reshape`.

**Challenge:** linear regression with tensors only, updating weights with hand-derived gradients.

**Done when:** you can predict output shapes without running the code.

---

### 02 Automatic Differentiation — Autograd

**Goal:** know where every gradient comes from.

**Topics:** leaf tensors, `grad_fn`, `backward()`, vector-Jacobian products, accumulation, `detach`, `no_grad`, `inference_mode`, custom functions.

```python
class Square(torch.autograd.Function):
    @staticmethod
    def forward(ctx, x):
        ctx.save_for_backward(x)
        return x * x

    @staticmethod
    def backward(ctx, grad_out):
        (x,) = ctx.saved_tensors
        return grad_out * 2 * x

x = torch.randn(5, dtype=torch.double, requires_grad=True)
print(torch.autograd.gradcheck(Square.apply, (x,)))
```

**Watch for:** forgetting to clear gradients; in-place edits to values needed by `backward`; expecting `.grad` on non-leaf tensors without `retain_grad()`.

**Challenge:** write a custom ReLU and a two-layer network trained without `torch.nn`.

**Done when:** your manual gradients match autograd.

---

### 03 Neural Network Construction with PyTorch

**Goal:** write clean, reusable modules.

**Topics:** `nn.Module`, parameters and buffers, containers, normalization, dropout, initialization, `state_dict`, hooks.

```python
from torch import nn

class ResidualBlock(nn.Module):
    def __init__(self, dim: int, dropout: float = 0.1):
        super().__init__()
        self.net = nn.Sequential(
            nn.LayerNorm(dim),
            nn.Linear(dim, dim * 4),
            nn.GELU(),
            nn.Linear(dim * 4, dim),
            nn.Dropout(dropout),
        )

    def forward(self, x):
        return x + self.net(x)

block = ResidualBlock(64)
print(sum(p.numel() for p in block.parameters()))
```

**Watch for:** layers kept in a plain Python list (their parameters aren't registered); calling `forward()` directly instead of `model(x)`.

**Challenge:** a configurable MLP using `nn.ModuleList`, with a hook that prints every layer's output shape.

**Done when:** you can calculate the parameter count by hand.

---

### 04 Data Pipeline and Dataset Engineering

**Goal:** feed the GPU correctly and fast.

**Topics:** `Dataset`, `IterableDataset`, `DataLoader`, workers, pinned memory, samplers, `collate_fn`, transforms, leakage.

```python
from torch.utils.data import Dataset, DataLoader
from torch.nn.utils.rnn import pad_sequence

class Sequences(Dataset):
    def __init__(self, data):
        self.data = data              # list of (1D tensor, int label)

    def __len__(self):
        return len(self.data)

    def __getitem__(self, i):
        return self.data[i]

def collate(batch):
    seqs, labels = zip(*batch)
    lengths = torch.tensor([len(s) for s in seqs])
    return pad_sequence(seqs, batch_first=True), lengths, torch.tensor(labels)

data = [(torch.arange(n), n % 2) for n in range(1, 33)]
loader = DataLoader(Sequences(data), batch_size=8, shuffle=True,
                    collate_fn=collate, pin_memory=torch.cuda.is_available())
```

**Watch for:** computing normalization statistics on test data; augmenting validation data; duplicated samples from an `IterableDataset` with several workers.

**Challenge:** time one pass with different `num_workers` values and explain the result.

**Done when:** you can tell whether data loading or the model is the bottleneck.

---

### 05 Training Neural Networks

**Goal:** write a training loop you can trust.

**Topics:** train and validation loops, losses, optimizers, schedulers, clipping, early stopping, checkpoints, TensorBoard.

```python
def run_epoch(model, loader, loss_fn, device, optimizer=None):
    training = optimizer is not None
    model.train(training)
    total, correct, count = 0.0, 0, 0
    with torch.set_grad_enabled(training):
        for x, y in loader:
            x, y = x.to(device), y.to(device)
            logits = model(x)
            loss = loss_fn(logits, y)
            if training:
                optimizer.zero_grad(set_to_none=True)
                loss.backward()
                torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                optimizer.step()
            total += loss.item() * y.size(0)
            correct += (logits.argmax(1) == y).sum().item()
            count += y.size(0)
    return total / count, correct / count
```

This version is for classification with a mean-reduced loss.

| Symptom | Check first |
|---|---|
| Loss is `NaN` | Learning rate, input values, unstable math |
| Loss is flat | Frozen parameters, optimizer's parameter list, labels |
| Great training, poor validation | Overfitting, leakage in the split, distribution difference |

**Watch for:** applying softmax before `nn.CrossEntropyLoss`.

**Challenge:** overfit a single batch to near-zero loss, with regularization off. Then train fully and resume from a checkpoint.

**Done when:** you can diagnose a failing run from its curves.

---

### 06 Computer Vision with PyTorch — Deep Practical Track

**Goal:** build, train and analyze vision models. This is the one domain implemented deeply.

| Stage | Build |
|---|---|
| 1 | Convolution arithmetic and a small CNN |
| 2 | Residual blocks and a small ResNet |
| 3 | Augmentation and regularization experiments |
| 4 | Transfer learning and fine-tuning |
| 5 | Detection and segmentation with pretrained models |
| 6 | A Vision Transformer's patch embedding and encoder |

Output size: `floor((input + 2·padding − dilation·(kernel − 1) − 1) / stride) + 1`

```python
from torchvision.models import resnet18, ResNet18_Weights

weights = ResNet18_Weights.DEFAULT
model = resnet18(weights=weights)
for p in model.parameters():
    p.requires_grad = False
model.fc = nn.Linear(model.fc.in_features, 5)   # new head is trainable
preprocess = weights.transforms()
optimizer = torch.optim.AdamW(model.fc.parameters(), lr=1e-3)
```

**Watch for:** wrong preprocessing for pretrained weights; frozen `BatchNorm` layers still updating running statistics in `train()` mode.

**Challenge:** compare a scratch CNN, a frozen backbone and a fine-tuned model on the same split. Report per-class metrics and inspect failures with Grad-CAM.

**Done when:** you can justify your model choice with evidence.

---

### 07 NLP and Transformers with PyTorch

**Goal:** understand how PyTorch powers Transformers. This is a focused introduction.

**Topics:** token IDs, padding masks, `nn.Embedding`, attention, `nn.TransformerEncoder`, running a pretrained model.

```python
ids = torch.tensor([[5, 8, 2, 0, 0], [7, 3, 9, 4, 1]])   # 0 = padding
pad = ids == 0                                           # True = ignore

emb = nn.Embedding(100, 64, padding_idx=0)
layer = nn.TransformerEncoderLayer(d_model=64, nhead=4, batch_first=True)
encoder = nn.TransformerEncoder(layer, num_layers=2)

h = encoder(emb(ids), src_key_padding_mask=pad)          # (2, 5, 64)
keep = (~pad).unsqueeze(-1)
pooled = (h * keep).sum(1) / keep.sum(1)                 # (2, 64)
```

This shows shapes only. A real model also needs positional information.

**Watch for:** mask conventions that differ between APIs; averaging over padding tokens.

**Challenge:** write scaled dot-product attention and compare it with `torch.nn.functional.scaled_dot_product_attention`.

**Done when:** you can state the shape at every step.

---

### 08 Advanced PyTorch

**Goal:** make training faster and lighter, with measurements.

**Order:** measure → fix the data pipeline → mixed precision → compile → memory techniques.

**Topics:** `torch.profiler`, `torch.amp`, `torch.compile`, gradient checkpointing, accumulation, `torch.func`, extensions.

```python
# model, loader, loss_fn, optimizer, device come from your Section 05 setup
use_amp = device.type == "cuda"
scaler = torch.amp.GradScaler("cuda", enabled=use_amp)
accum = 4
optimizer.zero_grad(set_to_none=True)

for step, (x, y) in enumerate(loader):
    x, y = x.to(device), y.to(device)
    with torch.autocast(device_type=device.type, dtype=torch.float16, enabled=use_amp):
        loss = loss_fn(model(x), y)
    scaler.scale(loss / accum).backward()
    if (step + 1) % accum == 0 or (step + 1) == len(loader):
        scaler.step(optimizer)
        scaler.update()
        optimizer.zero_grad(set_to_none=True)
```

A final group smaller than `accum` gets slightly less weight in this simple version.

**Watch for:** benchmarking without warmup or synchronization; clipping gradients before `scaler.unscale_(optimizer)`.

**Challenge:** report time per epoch, peak memory and accuracy for baseline, AMP and AMP with compile.

**Done when:** every speed claim has a number behind it.

---

### 09 Distributed Training

**Goal:** scale training across GPUs.

| Term | Meaning |
|---|---|
| World size | Total number of processes |
| Rank | A process's global ID |
| Local rank | Its ID on one machine |

```python
# train_ddp.py: run with  torchrun --nproc_per_node=2 train_ddp.py
import os
import torch
import torch.distributed as dist
from torch.nn.parallel import DistributedDataParallel as DDP

def main():
    dist.init_process_group("nccl")
    local_rank = int(os.environ["LOCAL_RANK"])
    torch.cuda.set_device(local_rank)
    model = DDP(torch.nn.Linear(10, 1).cuda(), device_ids=[local_rank])
    opt = torch.optim.SGD(model.parameters(), lr=0.01)
    loss = model(torch.randn(8, 10).cuda()).pow(2).mean()
    loss.backward()
    opt.step()
    dist.destroy_process_group()

if __name__ == "__main__":
    main()
```

**Hardware limit:** this script needs two NVIDIA GPUs. A free Colab T4 runtime gives you one, so use `--nproc_per_node=1` to check the setup. That shows no speedup.

**Watch for:** missing `DistributedSampler` or `sampler.set_epoch(epoch)`; every rank writing the same checkpoint.

**Challenge:** convert your Section 05 trainer to DDP. Then explain when FSDP is needed.

**Done when:** you can explain what is synchronized, and when.

---

### 10 Model Saving, Inference, and Deployment

**Goal:** turn a trained model into a reliable service.

**Topics:** `state_dict`, safe loading, `torch.export`, ONNX, quantization, pruning, FastAPI, Docker, monitoring.

```python
model = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Linear(8, 2))
torch.save(model.state_dict(), "model.pt")

model.load_state_dict(torch.load("model.pt", map_location="cpu", weights_only=True))
model.eval()

example = torch.randn(1, 4)
with torch.inference_mode():
    out = model(example)

exported = torch.export.export(model, (example,))
torch.export.save(exported, "model.pt2")
```

By default, the exported shapes are fixed to the example. Use `dynamic_shapes` for variable batch sizes.

**Watch for:** forgetting `eval()`; loading untrusted files with `weights_only=False`; preprocessing that differs between training and serving.

**Challenge:** serve your vision model with FastAPI in Docker (run Docker outside Colab). Report p50 and p95 latency and throughput.

**Done when:** someone else can run your model from your instructions.

---

```mermaid
flowchart LR
    A[01 Tensors] --> B[02 Autograd] --> C[03 nn.Module] --> D[04 Data] --> E[05 Training]
    E --> F[06 Computer Vision]
    E --> G[07 NLP & Transformers]
    F --> H[08 Advanced]
    G --> H --> I[09 Distributed] --> J[10 Deployment]
```

| # | Module | Folder | Focus |
|---|---|---|---|
| 01 | PyTorch Fundamentals | `01_fundamentals/` | Tensors, devices, memory |
| 02 | Autograd | `02_autograd/` | How gradients actually work |
| 03 | Neural Network Construction | `03_nn_module/` | `nn.Module`, losses, optimizers |
| 04 | Data Pipeline | `04_data_pipeline/` | `Dataset`, `DataLoader` |
| 05 | Training | `05_training/` | Reusable training loop |
| 06 | Computer Vision | `06_computer_vision/` | **Deep track** (from scratch) |
| 07 | NLP & Transformers | `07_nlp_transformers/` | PyTorch as the foundation |
| 08 | Advanced PyTorch | `08_advanced/` | AMP, hooks, profiling, compile |
| 09 | Distributed Training | `09_distributed/` | DDP |
| 10 | Save, Inference, Deploy | `10_deployment/` | FastAPI, Docker, ONNX |

*(Folder names are suggestions; adapt them to your repo layout.)*

---

### 01. PyTorch Fundamentals

**Goal:** be fluent with tensors, the object everything else is built on.

#### Creation, dtypes, shapes

```python
import torch

a = torch.tensor([[1, 2], [3, 4]])               # from data (dtype inferred: int64)
b = torch.zeros(2, 3)                            # float32 by default
c = torch.rand(2, 3)                             # uniform [0, 1)
d = torch.randn(2, 3)                            # standard normal
e = torch.arange(0, 10, 2)
f = torch.linspace(0, 1, steps=5)
g = torch.zeros_like(d)

x = torch.randn(4, 3, dtype=torch.float32)
print(x.shape, x.ndim, x.numel(), x.dtype)
x16 = x.to(torch.float16)                        # dtype conversion returns a new tensor
```

**Common mistake:** mixing dtypes. `float32 @ float64` errors, and `Long` targets are required for `CrossEntropyLoss` class indices, while `float` is expected for `MSELoss`.

#### Indexing and slicing

```python
x = torch.arange(24).reshape(2, 3, 4)
x[0]            # first "batch" item -> (3, 4)
x[:, 1, :]      # all batch, row 1  -> (2, 4)
x[..., -1]      # last column       -> (2, 3)
mask = x > 10
x[mask]         # boolean indexing returns a 1-D COPY
x[:, [0, 2], :] # advanced (fancy) indexing returns a copy; basic slicing returns a view
```

#### Reshaping and views

```python
x = torch.arange(12)
v = x.view(3, 4)         # view: shares memory, requires compatible strides
r = x.reshape(3, 4)      # view if possible, otherwise copies
p = v.permute(1, 0)      # swaps dims, no copy -> non-contiguous
p2 = p.contiguous()      # makes a contiguous copy
u = x.unsqueeze(0)       # add dim: (1, 12);  squeeze() removes size-1 dims
v[0, 0] = 99
print(x[0])              # 99 — they share storage!
```

#### Arithmetic, broadcasting, matmul, reductions

```python
a = torch.randn(3, 1)
b = torch.randn(1, 4)
c = a + b                     # broadcasting -> (3, 4)
```

Broadcasting rule: align shapes from the **right**; dimensions are compatible if equal or one of them is 1.

```python
A, B = torch.randn(2, 3), torch.randn(3, 4)
C = A @ B                      # matmul (2, 4); also torch.matmul / torch.mm
batch = torch.randn(8, 2, 3) @ B     # batched matmul via broadcasting -> (8, 2, 4)
x = torch.randn(4, 5)
x.sum(), x.sum(dim=0), x.mean(dim=1, keepdim=True), x.max(dim=1)   # reductions
x.argmax(dim=1)
```

**Common mistake:** elementwise `*` vs matrix `@`; and forgetting `keepdim=True`, then getting an unintended broadcast.

#### In-place vs out-of-place

```python
x = torch.ones(3)
y = x + 1       # out-of-place: new tensor
x.add_(1)       # trailing underscore = in-place: modifies x
```

In-place ops save memory but can break autograd if they overwrite a value needed for the backward pass (you'll see `RuntimeError: ... modified by an inplace operation`). Default to out-of-place unless you have a reason.

#### Devices and NumPy interop

```python
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
x = torch.randn(3, 3).to(device)
x_cpu = x.cpu()

import numpy as np
n = np.ones(3)
t = torch.from_numpy(n)      # shares memory with n (CPU only)
n2 = t.numpy()               # shares memory; fails if t is on GPU or requires grad
n3 = t.detach().cpu().numpy()   # the safe general pattern
```

#### Memory concepts to remember
- A tensor = storage + shape + stride + offset + dtype + device.
- Views share storage; clones don't (`x.clone()`).
- CPU↔GPU copies are expensive; GPU ops are async.

#### Exercises
1. Create a `(2, 3, 4)` tensor and extract the last element of every row using three different methods.
2. Prove that `transpose` shares memory and that `.contiguous()` doesn't. (Hint: `data_ptr()`.)
3. Compute pairwise distances between two sets of points **without** a loop, using broadcasting.
4. Time a `4096×4096` matmul on CPU vs GPU. Use `torch.cuda.synchronize()` correctly.

> ✅ **Checkpoint:** explain why `x.view(...)` can fail after a `transpose` while `reshape` succeeds.

---

### 02. Automatic Differentiation — Autograd

**This is the most important module.** If you understand autograd, training loops stop being magic.

#### What and why
Automatic differentiation computes exact derivatives of a program composed of differentiable primitives by applying the **chain rule** to a recorded sequence of operations. (It's neither symbolic differentiation nor numerical finite differences.) PyTorch uses **reverse-mode** AD, which is efficient when many inputs (parameters) feed into one scalar output (loss) — exactly the training scenario.

#### The graph

```python
x = torch.tensor(2.0, requires_grad=True)
w = torch.tensor(3.0, requires_grad=True)
b = torch.tensor(1.0, requires_grad=True)

y = w * x + b          # y = 7
loss = y ** 2          # loss = 49

print(loss.grad_fn)             # <PowBackward0 ...>
print(loss.grad_fn.next_functions)

loss.backward()
print(x.grad, w.grad, b.grad)   # dloss/dx = 2y*w = 42, /dw = 2y*x = 28, /db = 2y = 14
```

```mermaid
flowchart LR
    x((x)) --> M["mul (w·x)"]
    w((w)) --> M
    M --> A["add (+b)"]
    b((b)) --> A
    A --> P["pow(2)"] --> L((loss))
    L -. backward .-> P -. .-> A -. .-> M
```

Key terms:
| Term | Meaning |
|---|---|
| `requires_grad` | Whether autograd tracks ops on this tensor. |
| **Leaf tensor** | Created by you (not the result of a tracked op). `x`, `w`, `b` above. Gradients are stored in `.grad`. |
| **Non-leaf tensor** | Result of an op on tracked inputs (`y`, `loss`). Has a `grad_fn`. Its `.grad` is not retained by default (use `y.retain_grad()`). |
| `grad_fn` | The backward node that knows how to compute gradients for the op that produced the tensor. |
| `.backward()` | Walks the graph in reverse and **accumulates** gradients into leaf `.grad`. |

#### Gradient accumulation (the classic gotcha)

```python
w = torch.tensor(1.0, requires_grad=True)
for _ in range(3):
    (w * 2).backward()
print(w.grad)    # tensor(6.): gradients ADD across backward() calls
w.grad.zero_()   # this is why training loops zero gradients
```

#### Graph lifetime
By default `backward()` **frees** the graph's saved buffers. Calling it twice on the same graph raises an error unless you pass `retain_graph=True` (rarely needed). Non-scalar outputs need a `gradient=` argument (the vector in a vector-Jacobian product):

```python
y = torch.randn(3, requires_grad=True) * 2
y.backward(torch.ones_like(y))
```

#### Turning tracking off

```python
with torch.no_grad():           # no graph is built — saves memory/time (eval, manual updates)
    pred = model(x)

with torch.inference_mode():    # stricter and potentially faster; for pure inference
    pred = model(x)             # tensors created inside can't later be used in autograd

z = y.detach()                  # shares data, cut from graph
x.requires_grad_(False)         # stop tracking on a leaf
```

`inference_mode` vs `no_grad`: inference mode disables more bookkeeping (e.g., version counters), but tensors created inside are "inference tensors" with restrictions on later autograd use. Use it when you're sure you only need inference.

#### Manual gradient descent (no `optim`)

```python
w = torch.randn(1, requires_grad=True)
for step in range(100):
    loss = ((w * 3.0 - 6.0) ** 2).mean()     # find w=2
    loss.backward()
    with torch.no_grad():
        w -= 0.05 * w.grad                   # in-place update must be outside tracking
    w.grad.zero_()
```

#### Common autograd mistakes
| Mistake | Symptom / Fix |
|---|---|
| Forgetting to zero grads | Loss behaves oddly; call `optimizer.zero_grad()` each step |
| Updating a leaf in-place with grad tracking on | `a leaf Variable that requires grad is being used in an in-place operation` → wrap in `no_grad` |
| Calling `.numpy()` on a tracked tensor | Use `.detach().cpu().numpy()` |
| Accumulating `loss` instead of `loss.item()` in logs | Memory leak (graph kept alive) |
| Breaking the graph accidentally via `.detach()`, `.item()`, `.data`, or NumPy round-trip | Gradient is `None` — check `.grad_fn` along the path |
| Backward twice on the same graph | `retain_graph=True` or restructure |
| Non-differentiable ops (argmax, rounding) in the loss path | Zero/no gradient; use a differentiable surrogate |

**Gradient checking:** `torch.autograd.gradcheck` compares analytic vs numerical gradients (use double precision).

#### Exercises
1. Compute gradients of `f(x)=sin(x²)+x³` by hand and with autograd; compare.
2. Build a tiny two-layer computation and print the chain of `grad_fn.next_functions`.
3. Show that `loss.item()` in a running total avoids retaining graphs.
4. Use `torch.autograd.grad` to compute a second derivative (`create_graph=True`).

> ✅ **Checkpoint:** explain what `backward()` does to `.grad` on leaf tensors, and why non-leaf tensors don't keep one.

---

### 03. Neural Network Construction with PyTorch

*Implementation workflow only — we're assuming you know what the layers do.*

#### `nn.Module`

```python
import torch
from torch import nn
import torch.nn.functional as F

class MLP(nn.Module):
    def __init__(self, in_dim: int, hidden: int, out_dim: int, p_drop: float = 0.1) -> None:
        super().__init__()                     # REQUIRED: sets up parameter/module tracking
        self.fc1 = nn.Linear(in_dim, hidden)   # assigned submodules are auto-registered
        self.fc2 = nn.Linear(hidden, out_dim)
        self.drop = nn.Dropout(p_drop)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = F.relu(self.fc1(x))
        x = self.drop(x)
        return self.fc2(x)                     # return raw logits (no softmax with CrossEntropyLoss)

model = MLP(784, 256, 10)
logits = model(torch.randn(32, 784))           # call the module, not .forward(), so hooks run
```

#### `nn.Module` vs `torch.nn.functional`

| | `nn.Module` layers (`nn.ReLU`, `nn.Linear`) | `F` functions (`F.relu`, `F.linear`) |
|---|---|---|
| State | Own parameters/buffers; registered automatically | Stateless: you pass everything in |
| Use for | Anything with learnable weights, or behavior depending on `train()/eval()` (Dropout, BatchNorm) | Stateless ops in `forward` (activations, pooling, losses) |

Note: `F.dropout` needs `training=self.training`, otherwise dropout stays active at eval. `nn.Dropout` handles this for you.

#### Parameters vs buffers

```python
class Scaler(nn.Module):
    def __init__(self, dim: int) -> None:
        super().__init__()
        self.scale = nn.Parameter(torch.ones(dim))            # learned; appears in parameters()
        self.register_buffer("running_mean", torch.zeros(dim))  # state, not learned; in state_dict, moves with .to()
    def forward(self, x): return x * self.scale - self.running_mean
```

Buffers are saved in `state_dict` and moved with `.to(device)` but aren't returned by `parameters()` so the optimizer ignores them. (BatchNorm's running stats are the textbook example.)

#### Containers and inspection

```python
seq = nn.Sequential(nn.Linear(10, 32), nn.ReLU(), nn.Linear(32, 2))
layers = nn.ModuleList([nn.Linear(8, 8) for _ in range(3)])   # use instead of a Python list!
heads = nn.ModuleDict({"cls": nn.Linear(8, 2), "reg": nn.Linear(8, 1)})

print(model)
for name, p in model.named_parameters():
    print(name, tuple(p.shape), p.requires_grad)

def count_params(m: nn.Module, trainable_only: bool = True) -> int:
    return sum(p.numel() for p in m.parameters() if (p.requires_grad or not trainable_only))
```

**Common mistake:** storing layers in a plain Python `list` — they won't be registered, so they won't train, move to GPU, or be saved.

#### Initialization

```python
def init_weights(m: nn.Module) -> None:
    if isinstance(m, nn.Linear):
        nn.init.kaiming_normal_(m.weight, nonlinearity="relu")
        nn.init.zeros_(m.bias)

model.apply(init_weights)    # recursively applies to all submodules
```

#### Losses and optimizers

```python
criterion = nn.CrossEntropyLoss()        # expects raw logits + Long class indices
# nn.MSELoss(), nn.BCEWithLogitsLoss() (raw logits + float targets), nn.L1Loss(), ...
optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=1e-2)
```

Freezing parts: `for p in model.fc1.parameters(): p.requires_grad_(False)`, and pass only trainable params to the optimizer if you want to be explicit.

#### Exercises
1. Build the same classifier with `nn.Sequential` and as a subclass; verify identical parameter counts.
2. Add a `register_buffer` counter that increments in `forward`; check it's in `state_dict()`.
3. Write a function that prints a per-layer parameter table.

> ✅ **Checkpoint:** explain what `super().__init__()` does and why `ModuleList` exists.

---

### 04. Data Pipeline and Dataset Engineering

#### How data flows

```mermaid
flowchart LR
    S[(Storage: disk/cloud)] --> W["Worker processes<br/>read + decode + transform"]
    W --> Q["Batch collation (collate_fn)"]
    Q --> P["Pinned CPU memory (pin_memory=True)"]
    P -->|".to(device, non_blocking=True)"| G[GPU]
```

#### Map-style `Dataset`

```python
from torch.utils.data import Dataset, DataLoader, random_split
import torch

class TensorPairs(Dataset):
    def __init__(self, x: torch.Tensor, y: torch.Tensor) -> None:
        assert len(x) == len(y)
        self.x, self.y = x, y
    def __len__(self) -> int:               # needed by samplers / len(loader)
        return len(self.x)
    def __getitem__(self, idx: int):         # returns ONE sample
        return self.x[idx], self.y[idx]

ds = TensorPairs(torch.randn(1000, 20), torch.randint(0, 3, (1000,)))
train_ds, val_ds = random_split(ds, [800, 200], generator=torch.Generator().manual_seed(42))
```

#### `DataLoader`

```python
train_loader = DataLoader(
    train_ds,
    batch_size=64,
    shuffle=True,             # reshuffle every epoch (train only)
    num_workers=2,            # parallel loading processes (Colab: 2 is a sane start)
    pin_memory=True,          # faster host->GPU copies
    drop_last=False,
    persistent_workers=True,  # keep workers alive between epochs (needs num_workers>0)
    prefetch_factor=2,        # batches prefetched per worker
)

for xb, yb in train_loader:
    xb = xb.to(device, non_blocking=True)
    yb = yb.to(device, non_blocking=True)
```

| Knob | What it does | Pitfall |
|---|---|---|
| `num_workers` | Parallel data loading | Too many → RAM/CPU contention; `0` = main process (easy debugging) |
| `pin_memory` | Page-locked host memory, faster async copy | Only helps with CUDA |
| `prefetch_factor` | Batches loaded ahead | Only valid when `num_workers > 0` |
| `shuffle` | Random order | Don't shuffle validation/test |
| `sampler` | Custom ordering (e.g., `WeightedRandomSampler` for class imbalance) | Mutually exclusive with `shuffle=True` |

#### `IterableDataset`
For streams or data too large for random access. You define `__iter__`; with multiple workers you must **shard** yourself using `torch.utils.data.get_worker_info()`, otherwise every worker yields duplicate data.

#### Collate functions (variable-length data)

```python
from torch.nn.utils.rnn import pad_sequence

def collate_pad(batch):
    seqs, labels = zip(*batch)
    lengths = torch.tensor([len(s) for s in seqs])
    padded = pad_sequence(seqs, batch_first=True, padding_value=0)
    return padded, lengths, torch.tensor(labels)
```

#### Transforms and splitting
Transforms (e.g., `torchvision.transforms.v2`) belong in `__getitem__` (CPU, on-the-fly). Apply **augmentation only to training data**; validation gets deterministic preprocessing. Split *before* any fitting of statistics (e.g., normalization means) to avoid leakage. When using `random_split` on one dataset with different transforms for train/val, create separate dataset objects (or wrap with a transform-applying subset class).

#### Debugging the pipeline
1. Set `num_workers=0` to get real tracebacks.
2. Pull one batch: `xb, yb = next(iter(loader))` and print shapes, dtypes, min/max.
3. Visualize a few samples (images/text) after transforms.
4. Time the loader alone (no model). If it's slower than the GPU step, your GPU is waiting.
5. Check label distribution per split.

#### Exercises
1. Write a `Dataset` that reads images from a folder with `Path.glob` and labels from the parent directory name.
2. Benchmark `num_workers ∈ {0, 2, 4}` with and without `pin_memory`.
3. Implement an `IterableDataset` that reads a large CSV in chunks with correct worker sharding.

> ✅ **Checkpoint:** describe, step by step, how one sample goes from disk to GPU.

---

### 05. Training Neural Networks

#### The loop, conceptually

```mermaid
flowchart LR
    A[Batch to device] --> B[Forward pass] --> C[Loss] --> D["zero_grad()"] --> E["loss.backward()"] --> F["(clip grads)"] --> G["optimizer.step()"] --> H["(scheduler.step())"]
    H --> A
```

Order notes: `zero_grad()` just needs to happen before `backward()` of the same step; `scheduler.step()` placement depends on the scheduler (per-epoch vs per-batch).

#### A complete, reusable training skeleton

```python
from __future__ import annotations
import time
from dataclasses import dataclass
from pathlib import Path
import torch
from torch import nn
from torch.utils.data import DataLoader

@dataclass
class TrainConfig:
    epochs: int = 10
    lr: float = 1e-3
    weight_decay: float = 1e-4
    grad_clip: float | None = 1.0
    patience: int = 5                       # early stopping
    ckpt_dir: str = "checkpoints"
    seed: int = 42

def train_one_epoch(model, loader, criterion, optimizer, device, grad_clip=None) -> tuple[float, float]:
    model.train()                                   # enable dropout/BN training behavior
    total_loss, correct, n = 0.0, 0, 0
    for xb, yb in loader:
        xb, yb = xb.to(device, non_blocking=True), yb.to(device, non_blocking=True)
        optimizer.zero_grad(set_to_none=True)       # slightly more efficient than zeroing
        logits = model(xb)
        loss = criterion(logits, yb)
        loss.backward()
        if grad_clip is not None:
            nn.utils.clip_grad_norm_(model.parameters(), grad_clip)
        optimizer.step()
        total_loss += loss.item() * xb.size(0)      # .item() -> python float (no graph kept)
        correct += (logits.argmax(1) == yb).sum().item()
        n += xb.size(0)
    return total_loss / n, correct / n

@torch.no_grad()
def evaluate(model, loader, criterion, device) -> tuple[float, float]:
    model.eval()                                    # disable dropout, BN uses running stats
    total_loss, correct, n = 0.0, 0, 0
    for xb, yb in loader:
        xb, yb = xb.to(device, non_blocking=True), yb.to(device, non_blocking=True)
        logits = model(xb)
        total_loss += criterion(logits, yb).item() * xb.size(0)
        correct += (logits.argmax(1) == yb).sum().item()
        n += xb.size(0)
    return total_loss / n, correct / n

def fit(model, train_loader, val_loader, cfg: TrainConfig, device) -> dict[str, list[float]]:
    torch.manual_seed(cfg.seed)
    model.to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.AdamW(model.parameters(), lr=cfg.lr, weight_decay=cfg.weight_decay)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=cfg.epochs)
    Path(cfg.ckpt_dir).mkdir(parents=True, exist_ok=True)

    history = {"train_loss": [], "val_loss": [], "train_acc": [], "val_acc": []}
    best_val, bad_epochs = float("inf"), 0

    for epoch in range(1, cfg.epochs + 1):
        t0 = time.time()
        tr_loss, tr_acc = train_one_epoch(model, train_loader, criterion, optimizer, device, cfg.grad_clip)
        va_loss, va_acc = evaluate(model, val_loader, criterion, device)
        scheduler.step()

        for k, v in zip(history, (tr_loss, va_loss, tr_acc, va_acc)):
            history[k].append(v)
        print(f"epoch {epoch:02d} | train {tr_loss:.4f}/{tr_acc:.3f} | val {va_loss:.4f}/{va_acc:.3f} "
              f"| lr {scheduler.get_last_lr()[0]:.2e} | {time.time()-t0:.1f}s")

        # checkpoint: everything needed to RESUME, not just weights
        torch.save({
            "epoch": epoch,
            "model": model.state_dict(),
            "optimizer": optimizer.state_dict(),
            "scheduler": scheduler.state_dict(),
            "val_loss": va_loss,
            "config": cfg.__dict__,
        }, Path(cfg.ckpt_dir) / "last.pt")

        if va_loss < best_val:
            best_val, bad_epochs = va_loss, 0
            torch.save(model.state_dict(), Path(cfg.ckpt_dir) / "best.pt")
        else:
            bad_epochs += 1
            if bad_epochs >= cfg.patience:
                print("early stopping"); break
    return history
```

#### Gradient inspection (debugging)

```python
def grad_norms(model: nn.Module) -> dict[str, float]:
    return {n: p.grad.norm().item() for n, p in model.named_parameters() if p.grad is not None}
```
Call after `backward()`, before `step()`. All `None` → graph broken; all ~0 → vanishing; huge/`nan` → exploding or bad data/LR.

#### Schedulers and clipping
- Step-based: `StepLR`, `MultiStepLR`; smooth: `CosineAnnealingLR`; adaptive: `ReduceLROnPlateau` (needs a metric in `.step(val_loss)`); warmup + decay: `OneCycleLR` (step **per batch**), `LinearLR` + `SequentialLR`.
- `clip_grad_norm_` rescales the *global* gradient norm; apply after `backward()`, before `step()`.

#### Debugging training problems

| Symptom | Likely causes to check |
|---|---|
| Loss is `nan` | LR too high, bad input data (`torch.isnan`), `log(0)`, fp16 overflow |
| Loss doesn't decrease | Wrong labels/dtype, missing `zero_grad` or wrong `lr`, model in `eval()`, frozen params, softmax before `CrossEntropyLoss` |
| Train ≫ val performance | Overfitting; more augmentation/regularization, less capacity |
| Good train, wrong eval | Forgot `model.eval()` / `no_grad`, train/eval preprocessing mismatch |
| GPU idle, slow epochs | Data-loader bottleneck |
| Out of memory | Reduce batch size, use AMP, gradient accumulation, checkpointing |

**Sanity test every new model:** overfit a single small batch (50–100 steps). If it can't hit near-zero loss, something is broken — find it before scaling up.

#### Exercises
1. Add resume-from-checkpoint to `fit`.
2. Log per-step loss, grad norm, and LR to a list; plot them.
3. Compare `StepLR`, `CosineAnnealingLR`, and `OneCycleLR` on the same model.

> ✅ **Checkpoint:** explain what changes between `model.train()` and `model.eval()`, and what `no_grad` does separately.

---
### 06. Computer Vision with PyTorch — Deep Practical Track

> **Computer Vision is the only domain implemented deeply from scratch in this module.** Everything here uses PyTorch (and `torchvision`, which is PyTorch's vision library). No TensorFlow/Keras.

#### 6.1 What Computer Vision is
Computer Vision (CV) is about getting useful information out of images and video: classification ("what is in this image?"), detection ("what and where?"), segmentation ("which pixels?"), and more. This track focuses on **image classification**, the foundation most other tasks build on.

#### 6.2 Images as tensors

- An image is a grid of **pixels**; each pixel has one value (grayscale) or three (RGB channels).
- PyTorch convention: **`(C, H, W)`** for a single image and **`(N, C, H, W)`** for a batch (channels-first). PIL/NumPy/matplotlib use **`(H, W, C)`**, so you'll `permute` often.
- Raw 8-bit pixels are in `[0, 255]`; models usually expect floats in `[0, 1]`, then **normalized** per channel: `(x - mean) / std`.

```python
import torch
from torchvision.transforms import v2 as T
from PIL import Image

img = Image.open("cat.jpg").convert("RGB")
tfm = T.Compose([
    T.Resize(256), T.CenterCrop(224),
    T.ToImage(), T.ToDtype(torch.float32, scale=True),     # -> float in [0,1], shape (3,224,224)
    T.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),  # ImageNet stats
])
x = tfm(img)
print(x.shape, x.dtype)        # torch.Size([3, 224, 224]) torch.float32
```

**Mistake:** using ImageNet mean/std on a custom dataset *trained from scratch* (use dataset statistics instead), or forgetting to apply the **exact same** preprocessing at inference.

#### 6.3 Augmentation
Augmentation applies random label-preserving changes to training images to improve generalization.

```python
train_tfm = T.Compose([
    T.RandomResizedCrop(64, scale=(0.7, 1.0)),
    T.RandomHorizontalFlip(),
    T.ColorJitter(0.2, 0.2, 0.2),
    T.ToImage(), T.ToDtype(torch.float32, scale=True),
    T.Normalize([0.5]*3, [0.5]*3),
])
eval_tfm = T.Compose([T.Resize(64), T.CenterCrop(64),
                      T.ToImage(), T.ToDtype(torch.float32, scale=True),
                      T.Normalize([0.5]*3, [0.5]*3)])
```
Only augment training data. Don't flip where orientation matters (e.g., digits, text).

#### 6.4 Convolution, pooling, feature maps in PyTorch

```python
x = torch.randn(8, 3, 64, 64)                      # (N, C, H, W)
conv = nn.Conv2d(in_channels=3, out_channels=16, kernel_size=3, padding=1)
fm = conv(x)                                       # feature maps: (8, 16, 64, 64)
pool = nn.MaxPool2d(2)                             # halves H and W
print(pool(fm).shape)                              # (8, 16, 32, 32)
```
Output size: `H_out = floor((H + 2p − d(k−1) − 1)/s + 1)`. `Conv2d` weights have shape `(out_ch, in_ch, kH, kW)`. Inspect them (`conv.weight.shape`) and visualize feature maps from intermediate layers (hooks help — see Section 08).

#### 6.5 The project: image classification, end to end

**Dataset:** a small, free, Colab-friendly dataset. Recommended path: start with **Fashion-MNIST** (grayscale, 28×28, `torchvision.datasets`) for debugging, then **CIFAR-10** (RGB, 32×32) for the real CNN; optionally a small custom folder dataset (e.g., Oxford-IIIT Pets subset or your own images) for transfer learning.

**Step 1 — Dataset preparation**

```python
from torchvision import datasets
from torch.utils.data import DataLoader, random_split

full = datasets.CIFAR10("data", train=True, download=True)
test = datasets.CIFAR10("data", train=False, download=True, transform=eval_tfm)
classes = full.classes

# Wrapper so train/val can have different transforms
class Wrap(torch.utils.data.Dataset):
    def __init__(self, subset, tfm): self.s, self.tfm = subset, tfm
    def __len__(self): return len(self.s)
    def __getitem__(self, i):
        img, y = self.s[i]; return self.tfm(img), y

train_raw, val_raw = random_split(full, [45000, 5000], generator=torch.Generator().manual_seed(42))
train_ds, val_ds = Wrap(train_raw, train_tfm_32), Wrap(val_raw, eval_tfm_32)   # define 32px transforms
```

**Step 2 — Data pipeline**

```python
train_loader = DataLoader(train_ds, batch_size=128, shuffle=True,  num_workers=2, pin_memory=True)
val_loader   = DataLoader(val_ds,   batch_size=256, shuffle=False, num_workers=2, pin_memory=True)
test_loader  = DataLoader(test,     batch_size=256, shuffle=False, num_workers=2, pin_memory=True)
```

**Step 3 — Model architecture (a small CNN from scratch)**

```python
def block(cin: int, cout: int) -> nn.Sequential:
    return nn.Sequential(
        nn.Conv2d(cin, cout, 3, padding=1, bias=False),
        nn.BatchNorm2d(cout), nn.ReLU(inplace=True),
        nn.Conv2d(cout, cout, 3, padding=1, bias=False),
        nn.BatchNorm2d(cout), nn.ReLU(inplace=True),
        nn.MaxPool2d(2),
    )

class SmallCNN(nn.Module):
    def __init__(self, num_classes: int = 10) -> None:
        super().__init__()
        self.features = nn.Sequential(block(3, 32), block(32, 64), block(64, 128))   # 32->16->8->4
        self.pool = nn.AdaptiveAvgPool2d(1)
        self.classifier = nn.Sequential(nn.Flatten(), nn.Dropout(0.3), nn.Linear(128, num_classes))
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.classifier(self.pool(self.features(x)))

model = SmallCNN().to(device)
print(count_params(model), "trainable parameters")
print(model(torch.randn(2, 3, 32, 32, device=device)).shape)    # sanity: (2, 10)
```

**Steps 4–5 — Training and validation** — reuse `fit(...)` from Section 05:

```python
cfg = TrainConfig(epochs=20, lr=2e-3, ckpt_dir="/content/drive/MyDrive/cifar_cnn")
history = fit(model, train_loader, val_loader, cfg, device)
```
First overfit a tiny subset to confirm the pipeline, then run the full training.

**Step 6 — Evaluation: confusion matrix, precision/recall/F1**

```python
from sklearn.metrics import confusion_matrix, classification_report
import numpy as np

@torch.no_grad()
def predict_all(model, loader, device):
    model.eval(); ys, ps, confs = [], [], []
    for xb, yb in loader:
        probs = model(xb.to(device)).softmax(1)
        conf, pred = probs.max(1)
        ys.append(yb); ps.append(pred.cpu()); confs.append(conf.cpu())
    return torch.cat(ys).numpy(), torch.cat(ps).numpy(), torch.cat(confs).numpy()

model.load_state_dict(torch.load(f"{cfg.ckpt_dir}/best.pt", map_location=device))
y_true, y_pred, conf = predict_all(model, test_loader, device)
print(classification_report(y_true, y_pred, target_names=classes))   # precision / recall / F1
cm = confusion_matrix(y_true, y_pred)                                # rows=true, cols=pred
```
(scikit-learn is used only for metrics; the model and training are PyTorch.) Accuracy can hide per-class problems, so always check the per-class table.

**Step 7 — Checkpoint saving:** done in `fit` (`last.pt` for resuming, `best.pt` for the best weights). Also save the class list and preprocessing config alongside weights:

```python
torch.save({"state_dict": model.state_dict(), "classes": classes,
            "img_size": 32, "mean": [0.5]*3, "std": [0.5]*3}, "cifar_cnn.pt")
```

**Step 8 — Inference**

```python
@torch.inference_mode()
def predict_image(model, pil_img, tfm, classes, device, topk: int = 3):
    model.eval()
    x = tfm(pil_img.convert("RGB")).unsqueeze(0).to(device)     # add batch dim
    probs = model(x).softmax(1).squeeze(0)
    top = probs.topk(topk)
    return [(classes[i], p.item()) for p, i in zip(top.values, top.indices)]
```

**Step 9 — Error analysis** (where real improvements come from)
1. Find the most-confident wrong predictions: `wrong = np.where(y_pred != y_true)[0]`, sort by `conf`.
2. Display them with true/predicted labels. Are labels wrong? Are images ambiguous? Is a class systematically confused (see the confusion matrix off-diagonal)?
3. Check performance by class, by brightness, by object size.
4. Decide on a fix: more augmentation, a class-balanced sampler, higher resolution, a better model, or data cleaning, then **change one thing at a time**.

#### 6.6 Transfer learning and fine-tuning

Pretrained vision models have learned general features from large datasets. Reuse them:

```python
from torchvision import models

weights = models.ResNet18_Weights.DEFAULT
model = models.resnet18(weights=weights)
preprocess = weights.transforms()                 # the exact preprocessing the weights expect

for p in model.parameters(): p.requires_grad_(False)          # 1) feature extraction: freeze backbone
model.fc = nn.Linear(model.fc.in_features, num_classes)       # new trainable head

optimizer = torch.optim.AdamW(model.fc.parameters(), lr=1e-3)

# 2) fine-tuning: unfreeze later layers with a smaller LR
for p in model.layer4.parameters(): p.requires_grad_(True)
optimizer = torch.optim.AdamW([
    {"params": model.layer4.parameters(), "lr": 1e-4},
    {"params": model.fc.parameters(),     "lr": 1e-3},
])
```
Notes: (a) use the weights' own transforms; (b) keep BatchNorm behavior in mind when freezing (consider `model.eval()` for frozen BN layers, or leave them training intentionally); (c) with small datasets, freeze more and use a lower LR. Check `torchvision.models` docs for current weight names.

#### 6.7 GPU-based vision training tips (T4)
- Use `pin_memory=True`, `num_workers=2`, `non_blocking=True`.
- Use **AMP with `float16`** (T4 doesn't have native bfloat16 support; see Section 08).
- Try `channels_last` memory format for CNNs: `model.to(memory_format=torch.channels_last)` and `x.to(memory_format=torch.channels_last)`. Benchmark it; it's not always faster.
- Batch size is bounded by 16 GB VRAM: watch `torch.cuda.max_memory_allocated()`.

#### Exercises
1. Calculate by hand the output shape of each layer in `SmallCNN`, then verify with a forward pass.
2. Visualize the first conv layer's filters and a few feature maps.
3. Ablation: train with and without augmentation; compare the val curves and confusion matrices.
4. Fine-tune ResNet-18 on a custom 3–5 class dataset and compare to the from-scratch CNN.

> ✅ **Checkpoint:** you can explain why the transform at inference must match the training/eval transform, and read a confusion matrix.

---

### 07. NLP and Transformers with PyTorch

*A practical introduction to how PyTorch carries NLP workloads, not an NLP/LLM course.*

#### 7.1 Text as tensors

```python
# Conceptual pipeline: text -> tokens -> token IDs -> tensor -> embeddings
vocab = {"<pad>": 0, "<unk>": 1, "pytorch": 2, "is": 3, "fun": 4}
ids = [vocab.get(t, 1) for t in "pytorch is fun".split()]     # [2, 3, 4]
x = torch.tensor(ids)                                         # shape (seq_len,)

emb = nn.Embedding(num_embeddings=len(vocab), embedding_dim=8, padding_idx=0)
print(emb(x.unsqueeze(0)).shape)                              # (1, 3, 8) = (batch, seq, dim)
```
`nn.Embedding` is a learnable lookup table: integer IDs in, vectors out.

#### 7.2 Padding, masks, batching
Sequences in a batch have different lengths. Pad to the longest and carry an **attention mask** (1 = real token, 0 = padding) so padding doesn't affect results. Use a `collate_fn` (Section 04) and keep tensors `(batch, seq)`.

#### 7.3 Attention and Transformer components in PyTorch

```python
import math
def scaled_dot_product_attention(q, k, v, mask=None):
    # q,k,v: (batch, heads, seq, head_dim)
    scores = q @ k.transpose(-2, -1) / math.sqrt(q.size(-1))
    if mask is not None:
        scores = scores.masked_fill(~mask, float("-inf"))
    return scores.softmax(-1) @ v

# PyTorch ships an optimized version (can use fused/flash kernels where supported):
out = F.scaled_dot_product_attention(q, k, v, attn_mask=None, is_causal=False)
```
PyTorch also provides `nn.MultiheadAttention`, `nn.TransformerEncoderLayer`, and `nn.TransformerEncoder`. A basic text classifier = embedding → Transformer encoder (or simpler pooling model) → linear head, trained with the same loop from Section 05.

#### 7.4 Pretrained Transformers with Hugging Face

Hugging Face `transformers` models (for most architectures) are `nn.Module`s, so everything you know applies: `.to(device)`, `state_dict`, `requires_grad`, `no_grad`, AMP.

```python
# pip install transformers   (Colab usually has it)
from transformers import AutoTokenizer, AutoModelForSequenceClassification

name = "distilbert-base-uncased-finetuned-sst-2-english"   # small, free, public model
tok = AutoTokenizer.from_pretrained(name)
hf_model = AutoModelForSequenceClassification.from_pretrained(name).to(device).eval()

batch = tok(["PyTorch is great", "This is confusing"], padding=True, truncation=True,
            return_tensors="pt").to(device)         # returns PyTorch tensors
with torch.inference_mode():
    logits = hf_model(**batch).logits
print(logits.softmax(-1))
print(hf_model.config.id2label)
```

#### 7.5 Fine-tuning overview
Same pattern as vision transfer learning: load pretrained weights, replace/attach a head for your labels, train with a small LR (e.g., `2e-5`–`5e-5` is typical for encoder fine-tuning), use AMP and a warmup scheduler, evaluate on held-out data. You can write the loop yourself in PyTorch (recommended for learning) or use the Hugging Face `Trainer` once you know what it does. Keep models small on a free T4 (DistilBERT-size, short sequence lengths).

**Why this matters:** PyTorch supplies tensors, autograd, devices, and `nn.Module`; the Transformer architecture is "just" modules composed from them.

#### Exercises
1. Build a bag-of-embeddings text classifier on a small public dataset.
2. Implement masked attention yourself and compare it against `F.scaled_dot_product_attention`.
3. Run a pretrained model, then print parameter counts and shapes of its first block.

> ✅ **Checkpoint:** explain what the attention mask does and why we pad.

---

### 08. Advanced PyTorch

#### 8.1 Custom autograd functions (introductory)

```python
class MyReLU(torch.autograd.Function):
    @staticmethod
    def forward(ctx, x: torch.Tensor) -> torch.Tensor:
        ctx.save_for_backward(x)                 # save what backward needs
        return x.clamp(min=0)
    @staticmethod
    def backward(ctx, grad_out: torch.Tensor) -> torch.Tensor:
        (x,) = ctx.saved_tensors
        return grad_out * (x > 0)

y = MyReLU.apply(torch.randn(5, requires_grad=True))
```
Verify with `torch.autograd.gradcheck` (double precision). Use custom Functions only when built-in ops can't express what you need.

#### 8.2 Hooks, buffers, custom layers

```python
activations: dict[str, torch.Tensor] = {}
def save_act(name):
    def hook(module, inputs, output): activations[name] = output.detach()
    return hook

h = model.features[0].register_forward_hook(save_act("block1"))   # forward hook
model(torch.randn(1, 3, 32, 32, device=device))
h.remove()                                                        # always remove hooks
# also: register_forward_pre_hook, register_full_backward_hook, tensor.register_hook (gradients)
```
Hooks are great for feature visualization, gradient debugging, and inspecting third-party models without editing their code. Custom layers are `nn.Module`s that use `nn.Parameter` and `register_buffer` (Section 03).

#### 8.3 Gradient accumulation

Simulate a bigger batch when memory is tight:

```python
accum = 4
optimizer.zero_grad(set_to_none=True)
for i, (xb, yb) in enumerate(train_loader):
    loss = criterion(model(xb.to(device)), yb.to(device)) / accum   # scale loss
    loss.backward()
    if (i + 1) % accum == 0:
        optimizer.step(); optimizer.zero_grad(set_to_none=True)
```
Caveat: BatchNorm statistics still reflect the micro-batch size.

#### 8.4 Mixed precision (`torch.amp`)
Run selected ops in lower precision (`float16`/`bfloat16`) to save memory and speed up Tensor Core math, while keeping numerically sensitive ops in `float32`.

```python
scaler = torch.amp.GradScaler("cuda")           # needed for float16 (loss scaling avoids underflow)
for xb, yb in train_loader:
    xb, yb = xb.to(device), yb.to(device)
    optimizer.zero_grad(set_to_none=True)
    with torch.autocast(device_type="cuda", dtype=torch.float16):
        loss = criterion(model(xb), yb)
    scaler.scale(loss).backward()
    scaler.unscale_(optimizer)                  # unscale before clipping
    nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    scaler.step(optimizer)
    scaler.update()
```
On a **T4 use `float16`** (with GradScaler). `bfloat16` doesn't need a scaler but isn't natively supported on T4 hardware (it's for Ampere and newer). Wrap only forward + loss in `autocast`.

#### 8.5 Memory-efficient training
Order of attack: smaller batch → AMP → gradient accumulation → **gradient checkpointing** → smaller model/resolution/sequence length. Also: avoid holding references to tensors you don't need; log `.item()`; delete big intermediates; `del` + `torch.cuda.empty_cache()` between experiments.

```python
from torch.utils.checkpoint import checkpoint
# trade compute for memory: recompute activations in backward instead of storing them
def forward(self, x):
    x = checkpoint(self.block1, x, use_reentrant=False)
    return self.block2(x)
```

#### 8.6 Profiling and performance debugging

```python
from torch.profiler import profile, ProfilerActivity
with profile(activities=[ProfilerActivity.CPU, ProfilerActivity.CUDA], record_shapes=True) as prof:
    for _ in range(5): model(x)
print(prof.key_averages().table(sort_by="cuda_time_total", row_limit=10))
```
Correct GPU timing:
```python
torch.cuda.synchronize(); t0 = time.perf_counter()
out = model(x)
torch.cuda.synchronize(); print(time.perf_counter() - t0)
```
Warm up first (first calls include one-time setup), then average. Common bottlenecks: data loading, tiny kernels with Python overhead, unnecessary host-device syncs (`.item()`, `.cpu()`, `print(tensor)` in loops), and non-contiguous/odd shapes.

#### 8.7 `torch.compile` (overview)
```python
compiled = torch.compile(model)         # PyTorch 2.x; first call is slow (compilation), later calls can be faster
```
It captures and optimizes your code; speedups depend on model/hardware, and it can fall back or recompile with dynamic shapes or Python control flow ("graph breaks"). **Measure before adopting**, and expect compile-time overhead on short Colab sessions.

#### 8.8 Reproducibility

```python
import random, numpy as np
def seed_everything(seed: int = 42) -> None:
    random.seed(seed); np.random.seed(seed)
    torch.manual_seed(seed); torch.cuda.manual_seed_all(seed)
seed_everything()
torch.use_deterministic_algorithms(True, warn_only=True)   # may need CUBLAS_WORKSPACE_CONFIG=:4096:8
torch.backends.cudnn.benchmark = False
```
**Limits:** full determinism isn't guaranteed across PyTorch versions, hardware, or some CUDA ops, and deterministic mode can be slower. Also seed `DataLoader` workers (`worker_init_fn` and a seeded `generator`).

#### Exercises
1. Measure memory and speed with/without AMP on your CIFAR CNN.
2. Profile a training step; identify the top three ops.
3. Use a hook to log gradient norms per layer.
4. Benchmark `torch.compile` on your model, including compile time.

> ✅ **Checkpoint:** explain what `GradScaler` prevents and why `bfloat16` doesn't need it.

---
### 09. Distributed Training

#### Why and when
Distributed training uses multiple devices to (a) train faster with larger effective batch sizes, or (b) fit models too large for one device. Don't reach for it before you've exhausted single-GPU options (AMP, accumulation, better data loading).

> ⚠️ **Colab note:** the free Colab runtime typically provides **one** GPU (often a single T4). You generally can't run real multi-GPU DDP there. For hands-on multi-GPU work you need a multi-GPU machine/cloud instance. On a single GPU or CPU you can still run DDP with the `gloo` backend and multiple processes to learn the mechanics (it won't speed anything up).

#### Concepts

| Concept | Meaning |
|---|---|
| **Data parallelism** | Every device holds a full model copy; each processes a different slice of the batch. |
| **`nn.DataParallel`** | Older single-process, multi-thread approach; generally **not recommended**. Prefer DDP. |
| **DDP** (`DistributedDataParallel`) | One process per device; gradients are **all-reduced** (averaged) across processes during `backward()` so replicas stay in sync. |
| **Process group** | The set of processes that communicate (`init_process_group`), with a backend (`nccl` for GPUs, `gloo` for CPU). |
| **Rank / world size** | Process ID / total number of processes. `local_rank` = GPU index on this machine. |
| **`DistributedSampler`** | Gives each rank a distinct shard of the dataset. Call `set_epoch(epoch)` each epoch to reshuffle. |
| **Communication overhead** | Gradient sync costs time; DDP overlaps it with the backward pass, but slow interconnects and small models limit scaling. |

```mermaid
flowchart LR
    subgraph GPU0
      M0[Model replica] --> G0[Grads]
    end
    subgraph GPU1
      M1[Model replica] --> G1[Grads]
    end
    G0 <-->|all-reduce average| G1
    G0 --> O0[Optimizer step]
    G1 --> O1[Optimizer step]
```
Since every rank applies the same averaged gradients with the same optimizer, the replicas stay identical.

#### Minimal DDP example (`train_ddp.py`)

```python
import os, torch, torch.distributed as dist
from torch import nn
from torch.nn.parallel import DistributedDataParallel as DDP
from torch.utils.data import DataLoader, TensorDataset
from torch.utils.data.distributed import DistributedSampler

def main() -> None:
    dist.init_process_group(backend="nccl" if torch.cuda.is_available() else "gloo")
    local_rank = int(os.environ.get("LOCAL_RANK", 0))
    rank, world = dist.get_rank(), dist.get_world_size()
    if torch.cuda.is_available():
        torch.cuda.set_device(local_rank)
        device = torch.device("cuda", local_rank)
    else:
        device = torch.device("cpu")

    ds = TensorDataset(torch.randn(2048, 20), torch.randint(0, 3, (2048,)))
    sampler = DistributedSampler(ds, shuffle=True)
    loader = DataLoader(ds, batch_size=64, sampler=sampler)    # no shuffle=True with a sampler

    model = nn.Sequential(nn.Linear(20, 64), nn.ReLU(), nn.Linear(64, 3)).to(device)
    model = DDP(model, device_ids=[local_rank] if device.type == "cuda" else None)
    opt = torch.optim.AdamW(model.parameters(), lr=1e-3)
    crit = nn.CrossEntropyLoss()

    for epoch in range(3):
        sampler.set_epoch(epoch)                      # IMPORTANT for correct shuffling
        for xb, yb in loader:
            xb, yb = xb.to(device), yb.to(device)
            opt.zero_grad(set_to_none=True)
            crit(model(xb), yb).backward()            # gradient all-reduce happens here
            opt.step()
        if rank == 0:                                 # log/save from one rank only
            print(f"epoch {epoch} done (world size {world})")
            torch.save(model.module.state_dict(), "ddp_ckpt.pt")   # .module = unwrapped model
    dist.destroy_process_group()

if __name__ == "__main__":
    main()
```

Launch with `torchrun`:
```bash
torchrun --standalone --nproc_per_node=2 train_ddp.py      # 2 processes (GPUs, or CPU w/ gloo)
```

**Common mistakes:** forgetting `DistributedSampler`/`set_epoch`; every rank saving/logging; using `model.state_dict()` of the DDP wrapper (keys get a `module.` prefix); unequal data per rank; effective batch size = per-GPU batch × world size, so adjust LR accordingly.

**Limitations:** needs more than one device to be meaningful; communication can dominate for small models; DDP replicates the full model on every GPU, so for models that don't fit on one GPU you'd look at sharded approaches like FSDP (out of scope here, but worth reading about).

> ✅ **Checkpoint:** explain what's synchronized in DDP (gradients) and what isn't (data).

---

### 10. Model Saving, Inference, and Deployment

#### 10.1 Saving and loading

**Save the `state_dict` (recommended), not the pickled whole model.**

```python
torch.save(model.state_dict(), "model.pt")                    # weights only

model = SmallCNN()                                            # recreate the architecture in code
state = torch.load("model.pt", map_location="cpu", weights_only=True)   # safer loading
model.load_state_dict(state)
model.to(device).eval()
```
`torch.load` uses pickle; load only trusted files. `weights_only=True` restricts what can be unpickled (and is the default in recent PyTorch versions — verify for your version). Use `map_location` when loading GPU-saved files on CPU.

**Full training checkpoint** (to resume): model + optimizer + scheduler + epoch + AMP scaler + RNG state, as in Section 05.

```python
ckpt = torch.load("last.pt", map_location=device)
model.load_state_dict(ckpt["model"]); optimizer.load_state_dict(ckpt["optimizer"])
start_epoch = ckpt["epoch"] + 1
```

**Versioning:** name artifacts like `cifar_cnn_v3_valacc0.884.pt`, and store alongside them a small JSON (git commit, config, classes, preprocessing, metrics, PyTorch version). Consider DVC, Hugging Face Hub, or a model registry for bigger projects.

#### 10.2 `train()` / `eval()` / no-grad modes
- `model.eval()` changes **layer behavior** (Dropout off, BatchNorm uses running stats).
- `torch.no_grad()` / `torch.inference_mode()` stop **graph recording**.
- For inference you want **both**: `model.eval()` and `with torch.inference_mode():`.

#### 10.3 Batch inference and CPU vs GPU

```python
@torch.inference_mode()
def predict_batches(model, loader, device) -> torch.Tensor:
    model.eval()
    return torch.cat([model(x.to(device, non_blocking=True)).softmax(1).cpu() for x, *_ in loader])
```
GPU shines for large batches; for a service handling one image at a time, a small model on CPU can be perfectly adequate and cheaper. **Measure latency** (p50/p95, after warm-up, with `synchronize()` on GPU) and throughput instead of guessing.

#### 10.4 Serialization and export (overview)

| Option | What it is | Notes |
|---|---|---|
| `state_dict` + code | Weights only | Simplest, most flexible; needs the model class |
| **TorchScript** (`torch.jit.script/trace`) | Serialized, Python-independent model | Older path; mostly maintenance mode, so check current docs before choosing it for new work |
| **`torch.export`** | Newer graph-capture/export path in PyTorch 2.x | Evolving; see docs |
| **ONNX** (`torch.onnx.export`) | Open interchange format; runs in ONNX Runtime and other engines | Great for cross-framework / cross-platform; verify numerical parity |

```python
dummy = torch.randn(1, 3, 32, 32)
torch.onnx.export(model.cpu().eval(), dummy, "cnn.onnx",
                  input_names=["image"], output_names=["logits"],
                  dynamic_axes={"image": {0: "batch"}, "logits": {0: "batch"}})
```
Always compare outputs of the exported model against the PyTorch model on sample inputs.

#### 10.5 Deployment project: CV model + FastAPI

**Design rules:** load the model **once at startup**, not per request; apply the *same* preprocessing as eval; run in `inference_mode`; return structured JSON; validate input.

```mermaid
flowchart LR
    C[Client] -->|POST /predict image| A[FastAPI]
    A --> P[Preprocess: decode, resize, normalize]
    P --> M["Model (loaded once)"]
    M --> R[Softmax, top-k]
    R -->|JSON| C
```

`app/main.py`:
```python
from __future__ import annotations
import io
from contextlib import asynccontextmanager
import torch
from fastapi import FastAPI, File, HTTPException, UploadFile
from PIL import Image, UnidentifiedImageError
from torchvision.transforms import v2 as T
from model import SmallCNN          # the same class used in training

state: dict = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    ckpt = torch.load("cifar_cnn.pt", map_location="cpu", weights_only=True)  # dict of tensors/lists/numbers
    model = SmallCNN(num_classes=len(ckpt["classes"]))
    model.load_state_dict(ckpt["state_dict"]); model.eval()                   # load ONCE
    state.update(
        model=model, classes=ckpt["classes"],
        tfm=T.Compose([T.Resize((32, 32)), T.ToImage(), T.ToDtype(torch.float32, scale=True),
                       T.Normalize(ckpt["mean"], ckpt["std"])]),
    )
    yield
    state.clear()

app = FastAPI(title="CIFAR CNN API", lifespan=lifespan)

@app.get("/health")
def health() -> dict: return {"status": "ok"}

@app.post("/predict")
async def predict(file: UploadFile = File(...), topk: int = 3) -> dict:
    try:
        img = Image.open(io.BytesIO(await file.read())).convert("RGB")
    except UnidentifiedImageError:
        raise HTTPException(status_code=400, detail="Invalid image file")
    x = state["tfm"](img).unsqueeze(0)
    with torch.inference_mode():
        probs = state["model"](x).softmax(1).squeeze(0)
    top = probs.topk(min(topk, len(state["classes"])))
    return {"predictions": [{"label": state["classes"][i], "probability": round(p.item(), 4)}
                            for p, i in zip(top.values, top.indices)]}
```
Run: `uvicorn app.main:app --host 0.0.0.0 --port 8000`, test with
`curl -F "file=@cat.jpg" http://localhost:8000/predict`.

**Note:** this endpoint does CPU inference inside an `async` function. For heavier models, offload blocking work with a threadpool (or define the route with plain `def`), batch requests, or move to a dedicated serving stack.

`Dockerfile` (CPU image, small and cheap):
```dockerfile
FROM python:3.11-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir torch torchvision --index-url https://download.pytorch.org/whl/cpu \
 && pip install --no-cache-dir -r requirements.txt     # fastapi, uvicorn, pillow, python-multipart
COPY app/ app/
COPY model.py cifar_cnn.pt ./
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```
```bash
docker build -t cv-api . && docker run -p 8000:8000 cv-api
```
(Docker isn't available in Colab; run this part on your own machine. For GPU serving you'd use an NVIDIA CUDA base image and the NVIDIA Container Toolkit.)

**Production considerations (awareness level):** request size limits, timeouts, batching, health checks, structured logging, monitoring latency/errors, model version in responses, a rollback plan, and security (never accept untrusted pickles).

#### Exercises
1. Export your CNN to ONNX and compare outputs with ONNX Runtime.
2. Measure CPU latency (p50/p95) of the API with 100 sequential requests.
3. Add a `/model-info` endpoint returning model version, classes, and preprocessing.

> ✅ **Checkpoint:** explain why the model is loaded at startup and what breaks if inference preprocessing differs from training.

---

---

## 9. Practical projects

Ten projects take you from tensors to a measured, containerized service. Each one produces **evidence**: assertions, curves, tables and numbers, not just working code.

All projects run on free resources (Colab free tier, public datasets, open models). **No paid APIs or expensive hardware.**

### 9.1 Project map

| # | Project | Difficulty | Modules | Primary evidence you produce |
|---|---|---|---|---|
| 1 | Tensor Operations Playground | ⭐ | 01 | ~20 passing `assert`s on views, strides and broadcasting |
| 2 | Autograd Gradient Explorer | ⭐⭐ | 02 | Hand vs autograd vs finite-difference gradient table |
| 3 | Custom Dataset and DataLoader | ⭐⭐ | 04 | Loader throughput table (samples/s) across settings |
| 4 | PyTorch Neural Network Trainer | ⭐⭐ | 05 | Resume-equivalence test passes |
| 5 | Fashion-MNIST Image Classifier | ⭐⭐ | 03–05 | MLP vs CNN curves and confusion matrix |
| 6 | CNN Image Classification (CIFAR-10) | ⭐⭐⭐ | 04–06 | Ablation table plus error analysis |
| 7 | Transfer Learning Image Classifier | ⭐⭐⭐ | 06 | Scratch vs frozen vs fine-tuned comparison |
| 8 | Pretrained Transformer Text Classifier | ⭐⭐⭐ | 07 | Your own loop reproducing a baseline metric |
| 9 | PyTorch Model Inference API | ⭐⭐⭐ | 10 | Passing `pytest` suite plus `/health` and `/predict` |
| 10 | Production-style CV Inference Service | ⭐⭐⭐⭐ | 06, 08, 10 | ONNX parity check plus p50/p95 latency report |

```mermaid
flowchart LR
    P1[1 Tensors] --> P2[2 Autograd]
    P2 --> P4[4 Trainer]
    P3[3 Data] --> P4
    P4 --> P5[5 Fashion-MNIST]
    P5 --> P6[6 CIFAR-10 CNN]
    P6 --> P7[7 Transfer learning]
    P4 --> P8[8 Text classifier]
    P7 --> P9[9 Inference API]
    P9 --> P10[10 Production CV service]
```

### 9.2 Engineering standards for every project

Treat each project like a small production repo. These rules are what separate a tutorial from engineering.

**Suggested repo layout**

```text
project/
├── README.md              # goal, how to run, results table, known limits
├── requirements.txt       # pinned: pip freeze | grep -E "torch|numpy|..."
├── configs/               # one YAML/dataclass per experiment
├── src/
│   ├── data.py            # Dataset, transforms, loaders
│   ├── model.py           # nn.Module definitions only
│   ├── train.py           # loop, checkpointing, logging
│   └── utils.py           # seed_everything, count_params, timers
├── tests/                 # pytest: shapes, gradients, resume, parity
├── notebooks/             # exploration only, never the source of truth
└── runs/                  # logs, checkpoints, metrics.json (gitignored)
```

**Definition of done (applies to all ten)**

- [ ] Runs end to end from a clean Colab runtime with one command or one "Run all"
- [ ] Seeds set; versions recorded (`torch.__version__`, CUDA, GPU name)
- [ ] At least one automated test that can actually fail
- [ ] Results reported as numbers in a table, with the config that produced them
- [ ] One honest "what didn't work" note (a failed experiment counts)
- [ ] Every speed or memory claim has a before and after measurement

**A minimal run-metadata helper** (put it in `utils.py` and call it at the top of every run):

```python
import json, platform, subprocess, time
import torch

def run_metadata(config: dict) -> dict:
    meta = {
        "time": time.strftime("%Y-%m-%d %H:%M:%S"),
        "python": platform.python_version(),
        "torch": torch.__version__,
        "cuda_build": torch.version.cuda,
        "device": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "cpu",
        "config": config,
    }
    try:
        meta["git_commit"] = subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"], stderr=subprocess.DEVNULL
        ).decode().strip()
    except Exception:
        meta["git_commit"] = None   # not a git repo (common in a fresh Colab)
    return meta

# json.dump(run_metadata(cfg.__dict__), open("runs/exp1/meta.json", "w"), indent=2)
```

**Experiment-log template** (one row per run in each project README):

| Run | Change vs previous | Seed | Val loss | Val acc | Time/epoch | Peak mem | Verdict |
|---|---|---|---|---|---|---|---|
| baseline | none | 42 | | | | | |
| +aug | RandomCrop, Flip | 42 | | | | | |

Change **one variable per run**. If two things change, you can't attribute the result.

---

### Project 1 · Tensor Operations Playground ⭐

**Objective:** a notebook of small experiments where every claim about tensors is an `assert`, not a comment.

**Concepts:** dtype, views vs copies, strides, broadcasting, matmul, device moves, NumPy interop.

**What to build**

1. **Storage-sharing proofs.** For each of `view`, `transpose`, `permute`, basic slicing, `reshape` (contiguous and non-contiguous input), `clone`, boolean-mask indexing and fancy indexing, assert whether storage is shared using `untyped_storage().data_ptr()`.
2. **Stride arithmetic.** Write a function that recomputes `x[i, j, k]` from `storage_offset()` and `stride()`, and assert it equals real indexing.
3. **Broadcasting.** Predict the output shape of 10 expressions *before* running them, then assert. Include the silent-bug case `(N, 1) - (N,)`.
4. **Pairwise distances without a loop**, checked against `torch.cdist`.
5. **Device benchmark** using the correct `synchronize()` pattern from Section 7.7.

```python
import torch

def shares_storage(a: torch.Tensor, b: torch.Tensor) -> bool:
    return a.untyped_storage().data_ptr() == b.untyped_storage().data_ptr()

def manual_index(t: torch.Tensor, idx: tuple[int, ...]) -> torch.Tensor:
    pos = t.storage_offset() + sum(i * s for i, s in zip(idx, t.stride()))
    return t.untyped_storage().__class__  # placeholder replaced below

# Cleaner: compare against a flat view of the storage
def manual_index(t: torch.Tensor, idx: tuple[int, ...]) -> float:
    flat = torch.empty(0, dtype=t.dtype).set_(t.untyped_storage())   # whole storage as 1-D
    pos = t.storage_offset() + sum(i * s for i, s in zip(idx, t.stride()))
    return flat[pos].item()

x = torch.arange(24).reshape(2, 3, 4)
p = x.permute(2, 0, 1)                       # non-contiguous view
assert shares_storage(x, p) and not p.is_contiguous()
assert manual_index(p, (1, 0, 2)) == p[1, 0, 2].item()
assert not shares_storage(x, x.clone())
assert not shares_storage(x, x[x > 5])       # boolean mask copies

a, b = torch.randn(5, 3), torch.randn(7, 3)
d = (a[:, None, :] - b[None, :, :]).pow(2).sum(-1).sqrt()   # (5, 7) via broadcasting
assert torch.allclose(d, torch.cdist(a, b), atol=1e-5)
```

**Acceptance criteria:** at least 20 assertions pass; the storage-sharing table has one row per operation; the benchmark states warmup count, repeat count and units.

**Failure modes to provoke on purpose:** `view` on a transposed tensor; `float32 @ float64`; `numpy()` on a tensor requiring grad; in-place op on a view of a tensor that `backward` needs.

**Stretch:** implement `as_strided`-based sliding windows and explain why writing to them is dangerous.

---

### Project 2 · Autograd Gradient Explorer ⭐⭐

**Objective:** prove to yourself what `backward()` computes, three independent ways.

**Concepts:** `requires_grad`, `grad_fn`, accumulation, `detach`, `no_grad`, `gradcheck`, higher-order gradients, VJPs.

**What to build**

1. **Three-way gradient table** for at least five functions (for example `sin(x²)+x³`, `softmax` followed by `log`, `x @ W` summed). For each: hand-derived, autograd, central finite difference.
2. **Graph walker** that recursively prints `grad_fn.next_functions` for a small network.
3. **Mistake gallery.** Reproduce each failure on purpose, show the error or symptom, then fix it: double `backward()`, in-place edit of a saved tensor, `.detach()` breaking the graph, accumulating `loss` instead of `loss.item()`, `.grad` on a non-leaf.
4. **Second derivative** with `torch.autograd.grad(..., create_graph=True)`.
5. **Custom `autograd.Function`** (ReLU, then a numerically stable `log1pexp`) verified with `gradcheck` and `gradgradcheck`.

```python
import torch

def finite_diff(f, x: torch.Tensor, eps: float = 1e-6) -> torch.Tensor:
    """Central difference gradient of scalar f at x (float64 recommended)."""
    g = torch.zeros_like(x)
    flat, gflat = x.view(-1), g.view(-1)
    for i in range(flat.numel()):
        orig = flat[i].item()
        flat[i] = orig + eps; fp = f(x).item()
        flat[i] = orig - eps; fm = f(x).item()
        flat[i] = orig
        gflat[i] = (fp - fm) / (2 * eps)
    return g

f = lambda x: (torch.sin(x ** 2) + x ** 3).sum()
x = torch.randn(4, dtype=torch.float64, requires_grad=True)

f(x).backward()
hand = 2 * x * torch.cos(x ** 2) + 3 * x ** 2           # derived on paper
num = finite_diff(f, x.detach().clone())
assert torch.allclose(x.grad, hand.detach())
assert torch.allclose(x.grad, num, atol=1e-5)
```

**Acceptance criteria:** all three methods agree within a stated tolerance; every custom Function passes `gradcheck`; the mistake gallery has the error text and the fix for each case.

**Deep-dive questions to answer in the README**

- Why is reverse mode the right choice when there are millions of parameters and one scalar loss?
- What does `retain_graph=True` keep alive, and what does it cost in memory?
- Why must `gradcheck` use `float64`?

**Stretch:** compute a full Jacobian of a small function with `torch.func.jacrev`, and compare it with a loop of `backward` calls.

---

### Project 3 · Custom Dataset and DataLoader ⭐⭐

**Objective:** build a data pipeline, then *measure* it until you know whether data loading or the model is the bottleneck.

**Concepts:** map-style and iterable datasets, `__getitem__`, transforms, `collate_fn`, samplers, workers, pinned memory, leakage.

**What to build**

1. A folder-based `ImageFolderLite` (`Path.glob`, label = parent directory name) **and** a CSV-backed dataset.
2. Reproducible train/val/test split with a seeded `Generator`; save the split indices to disk.
3. `WeightedRandomSampler` for an imbalanced dataset; verify class frequencies in the sampled batches.
4. An `IterableDataset` with **correct worker sharding**.
5. A loader benchmark harness over `num_workers`, `pin_memory`, `batch_size` and `persistent_workers`.

```python
import time, itertools
import torch
from torch.utils.data import IterableDataset, DataLoader, get_worker_info

class ShardedRange(IterableDataset):
    def __init__(self, n: int): self.n = n
    def __iter__(self):
        info = get_worker_info()
        wid, nw = (info.id, info.num_workers) if info else (0, 1)
        return iter(range(wid, self.n, nw))     # each worker takes every nw-th item

# Sharding test: with 3 workers, the union must equal range(n) with no duplicates
items = [int(x) for b in DataLoader(ShardedRange(100), batch_size=10, num_workers=3) for x in b]
assert sorted(items) == list(range(100))

def bench_loader(loader: DataLoader, max_batches: int = 50, warmup: int = 3) -> float:
    """Samples per second, loader only (no model)."""
    it = iter(loader)
    for _ in range(warmup): next(it)
    t0, n = time.perf_counter(), 0
    for xb, *_ in itertools.islice(it, max_batches):
        n += xb.size(0)
    return n / (time.perf_counter() - t0)
```

**Benchmark grid to report**

| num_workers | pin_memory | persistent_workers | batch_size | samples/s |
|---|---|---|---|---|
| 0 | False | n/a | 128 | |
| 2 | True | True | 128 | |
| 4 | True | True | 128 | |

**Acceptance criteria:** sharding test passes; the split is deterministic across runs; the README states which setting won and *why* (CPU count on Colab, decode cost, transfer cost).

**Failure modes to provoke:** normalization statistics computed on the full dataset (leakage); augmentation applied to validation; `shuffle=True` combined with a `sampler`; workers each re-opening one shared file handle.

**Stretch:** compare reading many small files from Drive against one extracted archive in `/content`, and report the speedup.

---

### Project 4 · PyTorch Neural Network Trainer ⭐⭐

**Objective:** a reusable `Trainer` whose resume behaviour is *proven*, not assumed.

**Concepts:** train/eval loops, schedulers, clipping, early stopping, checkpoint/resume, logging, RNG state.

**What to build**

1. `Trainer` class with hooks or callbacks: `on_epoch_end`, early stopping, best-checkpoint saving.
2. A checkpoint containing model, optimizer, scheduler, scaler (if used), epoch, best metric and RNG state, written **atomically** (temp file, then `os.replace`).
3. Optional AMP, gradient accumulation and gradient clipping, each switchable by config.
4. Per-step logging of loss, learning rate and gradient norm.

**The resume-equivalence test** (the single most valuable test in the repo):

```python
import copy, torch

def test_resume_matches_uninterrupted(make_trainer, tmp_path):
    # Run A: 4 epochs straight through
    ta = make_trainer(seed=0, ckpt_dir=tmp_path / "a")
    ta.fit(epochs=4)

    # Run B: 2 epochs, "crash", rebuild everything, resume for 2 more
    tb = make_trainer(seed=0, ckpt_dir=tmp_path / "b")
    tb.fit(epochs=2)
    tb2 = make_trainer(seed=999, ckpt_dir=tmp_path / "b")   # different seed on purpose
    tb2.resume()
    tb2.fit(epochs=4)

    for (n, pa), (_, pb) in zip(ta.model.state_dict().items(), tb2.model.state_dict().items()):
        assert torch.allclose(pa, pb, atol=1e-6), f"mismatch in {n}"
```

For this to pass, the `DataLoader` order must also be reproducible: seed its `generator`, and restore it or re-derive it from `(seed, epoch)`. If you restore only the model and optimizer, your resumed run is a *different* experiment, which is exactly the bug this test catches.

**Acceptance criteria:** resume-equivalence test passes on CPU; training a tiny model on a synthetic task reaches near-zero loss on one batch (overfit test); a deliberately injected `NaN` is detected and stops training with a clear message.

**Stretch:** add `ReduceLROnPlateau` support (it needs a metric in `.step()`), and a `fit` that handles a mid-epoch interruption.

---

### Project 5 · Fashion-MNIST Image Classifier ⭐⭐

**Objective:** compare an MLP and a small CNN on identical data, using your Project 4 trainer.

**Concepts:** image tensors, `torchvision.datasets`, normalization from *training* statistics, GPU training, per-class metrics.

**What to build**

1. MLP and CNN with a matched parameter budget (report both counts).
2. Normalization statistics computed on the training split only.
3. Curves (loss and accuracy), confusion matrix, per-class F1.
4. A "same budget" comparison: CNN vs MLP at roughly equal parameter counts.

**Acceptance criteria:** the overfit-one-batch test passes before full training; the README names the two most-confused classes and states a hypothesis for each confusion (typically shirt vs T-shirt vs pullover).

**Stretch:** replace the flatten-plus-MLP with global average pooling and show how parameter count and accuracy change.

---

### Project 6 · CNN Image Classification Project (CIFAR-10) ⭐⭐⭐

**Objective:** the complete pipeline from Section 06 (data → training → evaluation → inference → error analysis), driven by experiments.

**Concepts:** augmentation, BatchNorm, AMP, `channels_last`, checkpoints, per-class metrics, error analysis.

**Experiment plan (one variable per run)**

| Run | Change | Question it answers |
|---|---|---|
| R0 | Baseline `SmallCNN`, no augmentation | What does overfitting look like here? |
| R1 | + RandomCrop and horizontal flip | How much does augmentation close the gap? |
| R2 | + label smoothing | Does it help calibration or accuracy? |
| R3 | + AdamW weight decay sweep | What is the sensitivity? |
| R4 | + OneCycleLR | Does the schedule matter more than the optimizer? |
| R5 | + AMP (`float16`) | Speed and memory change, accuracy unchanged? |
| R6 | + `channels_last` | Faster on your GPU or not? |

**Error analysis deliverable**

```python
import numpy as np

def top_confident_errors(y_true, y_pred, conf, k=16):
    wrong = np.where(y_pred != y_true)[0]
    return wrong[np.argsort(-conf[wrong])[:k]]       # highest-confidence mistakes first
```

For the 16 worst mistakes, classify each as *label noise*, *ambiguous image* or *real model failure*, and report the counts. This tells you whether to fix data or model.

**Acceptance criteria:** ablation table complete; the checkpoint stores weights, class list and preprocessing; the inference function reproduces eval accuracy on 100 test images through the single-image path (catches preprocessing mismatch).

**Stretch:** calibration check. Plot reliability (confidence vs accuracy in bins) and compute expected calibration error.

---

### Project 7 · Transfer Learning Image Classifier ⭐⭐⭐

**Objective:** decide *with evidence* when pretrained weights beat training from scratch.

**Concepts:** pretrained weights, freezing, discriminative learning rates, BatchNorm behaviour, matching preprocessing.

**Experiment matrix**

| Strategy | Trainable | LR | Expected behaviour to verify |
|---|---|---|---|
| Scratch CNN | all | 1e-3 | Baseline from Project 6 |
| Feature extraction | head only | 1e-3 | Fast, strong on tiny data |
| Partial fine-tune | last block + head | 1e-4 / 1e-3 | Usually the best trade-off |
| Full fine-tune | all | 1e-5 to 1e-4 | Risk of forgetting on tiny data |

Run each at **three dataset sizes** (for example 50, 200 and 1000 images per class) and plot accuracy against dataset size. The crossover point is the real finding.

**Frozen-BatchNorm check** (a classic silent bug):

```python
def freeze_bn_stats(model: torch.nn.Module) -> None:
    for m in model.modules():
        if isinstance(m, torch.nn.modules.batchnorm._BatchNorm):
            m.eval()                                  # stop running-stat updates
            for p in m.parameters(): p.requires_grad_(False)

# After model.train(), call freeze_bn_stats(model) again: train() flips BN back to training mode.
```

**Acceptance criteria:** preprocessing comes from `weights.transforms()`; trainable-parameter counts are reported per strategy; the README states the dataset size at which scratch training catches up (or that it didn't).

**Stretch:** add layer-wise learning-rate decay and compare it with a two-group setup.

---

### Project 8 · Pretrained Transformer Text Classifier ⭐⭐⭐

**Objective:** fine-tune a small encoder with **your own loop** and match a reference result.

**Concepts:** tokenization, padding and attention masks, Hugging Face and PyTorch interop, AMP, small learning rates, warmup.

**What to build**

1. Tokenize a modest public dataset subset. Use dynamic padding in a `collate_fn` rather than padding everything to a fixed maximum.
2. A training loop with AdamW, linear warmup then decay, gradient clipping and AMP.
3. A baseline for honesty: TF-IDF plus logistic regression with scikit-learn. If the Transformer doesn't clearly win, say so.
4. A shape trace through the first encoder block, using forward hooks.

```python
from transformers import get_linear_schedule_with_warmup
from torch.utils.data import DataLoader

def collate(batch, tok):
    texts, labels = zip(*batch)
    enc = tok(list(texts), padding=True, truncation=True, max_length=128, return_tensors="pt")
    enc["labels"] = torch.tensor(labels)
    return enc

total_steps = len(train_loader) * epochs
sched = get_linear_schedule_with_warmup(optimizer, int(0.06 * total_steps), total_steps)
# call sched.step() once per optimizer step, not per epoch
```

**Acceptance criteria:** the loop matches your Project 4 trainer's behaviour; padding is dynamic and a test confirms padded positions don't change the output (compare a sequence alone vs padded in a batch, within tolerance, in `eval()` mode); the README reports sequence-length distribution and the truncation choice.

**Stretch:** mean-pool vs `[CLS]` pooling comparison; freeze the lower layers and report the memory saved.

---

### Project 9 · PyTorch Model Inference API ⭐⭐⭐

**Objective:** a FastAPI service whose behaviour is covered by tests and whose failure modes are handled.

**Concepts:** load-once startup, preprocessing parity, `inference_mode`, input validation, error handling.

**API contract**

| Endpoint | Method | Success | Failure |
|---|---|---|---|
| `/health` | GET | `200 {"status": "ok"}` | n/a |
| `/predict` | POST (multipart image) | `200` with top-k predictions and model version | `400` invalid image; `413` too large; `422` bad `topk` |
| `/model-info` | GET | `200` version, classes, preprocessing | n/a |

**Tests with `pytest` and `TestClient`**

```python
import io
from fastapi.testclient import TestClient
from PIL import Image
from app.main import app

def png_bytes(size=(32, 32)):
    buf = io.BytesIO(); Image.new("RGB", size, (120, 30, 200)).save(buf, "PNG"); return buf.getvalue()

def test_health():
    with TestClient(app) as c:                     # context manager runs lifespan (loads model)
        assert c.get("/health").json() == {"status": "ok"}

def test_predict_returns_topk_summing_below_one():
    with TestClient(app) as c:
        r = c.post("/predict?topk=3", files={"file": ("x.png", png_bytes(), "image/png")})
        assert r.status_code == 200
        probs = [p["probability"] for p in r.json()["predictions"]]
        assert len(probs) == 3 and sum(probs) <= 1.0001

def test_rejects_non_image():
    with TestClient(app) as c:
        r = c.post("/predict", files={"file": ("x.txt", b"not an image", "text/plain")})
        assert r.status_code == 400
```

**Parity test.** Run the same 20 images through the training-time eval pipeline and through the API; assert the predicted classes are identical. This is the test that catches resize or normalization drift.

**Acceptance criteria:** all tests pass; the model loads once; an oversized upload is rejected before decoding; CPU inference does not block the event loop (plain `def` route or a threadpool).

**Stretch:** request-level micro-batching with a short wait window, with a before and after throughput measurement.

---

### Project 10 · Production-style Computer Vision Inference Service ⭐⭐⭐⭐

**Objective:** close the gap between "works in a notebook" and "runs reliably", with numbers.

**Concepts:** Docker, ONNX export and parity checks, latency benchmarking, logging, model versioning, configuration through environment variables.

**What to build**

1. Project 9's service, containerized on a CPU image.
2. An ONNX export with dynamic batch axis and a **parity test** against PyTorch.
3. An optional ONNX Runtime backend selected by an environment variable (`BACKEND=torch|onnx`).
4. Structured JSON logs with request id, latency and model version.
5. A load-test script and a results table in the README.

**ONNX parity test**

```python
import numpy as np, onnxruntime as ort, torch

def test_onnx_matches_torch(model, onnx_path="cnn.onnx"):
    model.eval()
    x = torch.randn(8, 3, 32, 32)
    with torch.inference_mode():
        ref = model(x).numpy()
    sess = ort.InferenceSession(onnx_path, providers=["CPUExecutionProvider"])
    out = sess.run(["logits"], {"image": x.numpy()})[0]
    np.testing.assert_allclose(ref, out, rtol=1e-3, atol=1e-5)
    assert (ref.argmax(1) == out.argmax(1)).all()
```

**Latency benchmark** (run it against the running container, after warmup):

```python
import time, statistics, httpx, numpy as np

def bench(url: str, img: bytes, n: int = 200, warmup: int = 20) -> dict:
    with httpx.Client(timeout=10) as c:
        for _ in range(warmup):
            c.post(url, files={"file": ("a.png", img, "image/png")})
        lat = []
        for _ in range(n):
            t0 = time.perf_counter()
            r = c.post(url, files={"file": ("a.png", img, "image/png")}); r.raise_for_status()
            lat.append((time.perf_counter() - t0) * 1000)
    return {"p50_ms": np.percentile(lat, 50), "p95_ms": np.percentile(lat, 95),
            "p99_ms": np.percentile(lat, 99), "rps_sequential": 1000 / statistics.mean(lat)}
```

**Report table (fill in with your numbers)**

| Backend | Image size | p50 (ms) | p95 (ms) | p99 (ms) | Container image size |
|---|---|---|---|---|---|
| PyTorch CPU | 32×32 | | | | |
| ONNX Runtime CPU | 32×32 | | | | |

Sequential latency is not throughput. For concurrency, use a load tool that issues parallel requests, and report both numbers separately.

**Acceptance criteria:** parity test passes; container starts with only environment variables for configuration; `/health` answers before traffic is sent; the README states the machine used and CPU count for every latency number; model version appears in every response and log line.

**Stretch:** quantize with ONNX Runtime and report the accuracy and latency change; add a drift signal (running mean of max-softmax confidence) exposed as a metric.

---

### Capstone checklist

Before calling Module 35 complete, a stranger should be able to do the following from your repo alone:

- [ ] Reproduce your best CIFAR-10 number within a stated tolerance
- [ ] Rebuild and run the container, then hit `/predict`
- [ ] Read your experiment tables and know what changed in each run
- [ ] Run the test suite and see resume, parity and API tests pass

---

## 10. Final course outcome

Each outcome below is something you can **demonstrate**, not just claim. Where possible, the evidence is a test or a number.

### 10.1 Competency matrix

| Outcome | You can show it by | Built in |
|---|---|---|
| Explain PyTorch's core abstractions and conceptual architecture | Drawing the path of `a @ b` from Python through dispatcher, autograd and kernel, without notes | Sections 3, 5 |
| Work confidently with tensors, views, dtypes and devices | Predicting shapes and storage sharing for 10 unseen expressions, then verifying | Project 1 |
| Understand, inspect and debug autograd | A three-way gradient table, and fixing five seeded autograd bugs | Project 2 |
| Build custom `nn.Module` models and layers | A residual block whose parameter count you compute by hand and confirm | Section 03 |
| Create efficient `Dataset` / `DataLoader` pipelines | A benchmark showing which setting wins and why | Project 3 |
| Write, debug and resume training loops | The resume-equivalence test passing | Project 4 |
| Build and evaluate CV models from scratch | An ablation table with per-class metrics and an error analysis | Projects 5–6 |
| Use and fine-tune pretrained models | Scratch vs frozen vs fine-tuned across dataset sizes | Project 7 |
| Explain how PyTorch underpins NLP and Transformers | Shape trace through an encoder block; masked-attention parity test | Project 8 |
| Use GPU acceleration, AMP and memory techniques effectively | Before and after time, peak memory and accuracy | Projects 6, 8 |
| Understand DDP and distributed concepts and limits | Explaining what is and isn't synchronized; running on `gloo` with 2 CPU processes | Section 09 |
| Save, load, export and serve models | Parity test plus a latency report | Projects 9–10 |
| Read and contribute to existing PyTorch codebases | Tracing an unfamiliar repo's training loop and finding where loss, optimizer and data are defined | Section 11 |

### 10.2 From-scratch drills

Do these from an **empty file**, with the docs open but no copy-paste. The time budgets are targets for fluency, not requirements.

| Drill | Time | Pass condition |
|---|---|---|
| Training loop on a synthetic regression task | 15 min | Loss decreases; you can explain each line |
| Overfit one batch of a CNN | 15 min | Near-zero loss in under 100 steps |
| Custom `Dataset` plus `collate_fn` for variable-length data | 20 min | Padded batch shapes correct; lengths returned |
| Scaled dot-product attention with a padding mask | 20 min | Matches `F.scaled_dot_product_attention` |
| Checkpoint save and resume | 15 min | Resumed loss curve continues smoothly |
| Convert a loop to AMP with correct `unscale_` before clipping | 15 min | No `NaN`; same accuracy within noise |

### 10.3 Self-assessment rubric

Be honest. A level counts only if you can do **everything** in it without help.

| Level | Description |
|---|---|
| **1 · Follows** | Runs the course notebooks; fixes errors by searching |
| **2 · Writes** | Builds a working training pipeline from an empty file |
| **3 · Diagnoses** | Locates shape, gradient, `NaN`, memory and slow-pipeline bugs from symptoms |
| **4 · Optimizes** | Profiles first, then makes a change and proves the speedup with numbers |
| **5 · Decides** | Chooses between optimizing a single GPU and scaling out, and justifies it with measurements |

### 10.4 What a finished module does *not* give you

PyTorch fluency is one important skill, but it doesn't make anyone an AI engineer by itself. It's a tool that sits on top of the fundamentals you already have: statistics, evaluation discipline, data quality, and the judgement to know when a simpler model is enough.

---

## 11. Resources

Prefer official documentation first, then papers for the *why*. PyTorch moves quickly. If something here behaves differently in your environment, check the docs for your installed version (`torch.__version__`).

### 11.1 Core documentation

| Topic | Link |
|---|---|
| PyTorch docs | <https://pytorch.org/docs/stable/> |
| Tutorials | <https://pytorch.org/tutorials/> |
| Performance tuning guide | <https://pytorch.org/tutorials/recipes/recipes/tuning_guide.html> |
| CUDA semantics | <https://pytorch.org/docs/stable/notes/cuda.html> |
| Broadcasting semantics | <https://pytorch.org/docs/stable/notes/broadcasting.html> |
| Autograd mechanics | <https://pytorch.org/docs/stable/notes/autograd.html> |
| Reproducibility | <https://pytorch.org/docs/stable/notes/randomness.html> |
| `torch.utils.data` | <https://pytorch.org/docs/stable/data.html> |
| Automatic mixed precision | <https://pytorch.org/docs/stable/amp.html> |
| Profiler | <https://pytorch.org/docs/stable/profiler.html> |
| `torch.compile` / compiler | <https://pytorch.org/docs/stable/torch.compiler.html> |
| `torch.export` | <https://pytorch.org/docs/stable/export.html> |
| DDP tutorial | <https://pytorch.org/tutorials/intermediate/ddp_tutorial.html> |
| FSDP tutorial | <https://pytorch.org/tutorials/intermediate/FSDP_tutorial.html> |
| torchvision | <https://pytorch.org/vision/stable/> |
| Hugging Face Transformers | <https://huggingface.co/docs/transformers> |
| FastAPI | <https://fastapi.tiangolo.com/> |
| ONNX Runtime | <https://onnxruntime.ai/docs/> |

### 11.2 Resources by module

| Module | Read or do |
|---|---|
| 01 Fundamentals | Broadcasting and tensor-view notes; the official "Tensors" tutorial |
| 02 Autograd | Autograd mechanics note; `torch.autograd.gradcheck` docs |
| 03 Networks | `nn.Module` docs; the `torch.nn.init` page; He et al., *Delving Deep into Rectifiers* (arXiv 1502.01852) |
| 04 Data | `torch.utils.data` docs, especially the multi-process loading section |
| 05 Training | Karpathy, *A Recipe for Training Neural Networks* <http://karpathy.github.io/2019/04/25/recipe/>; Loshchilov & Hutter, *Decoupled Weight Decay Regularization* (arXiv 1711.05101) |
| 06 Vision | He et al., *Deep Residual Learning* (arXiv 1512.03385); Ioffe & Szegedy, *Batch Normalization* (arXiv 1502.03167); Selvaraju et al., *Grad-CAM* (arXiv 1610.02391); Dosovitskiy et al., *ViT* (arXiv 2010.11929) |
| 07 NLP | Vaswani et al., *Attention Is All You Need* (arXiv 1706.03762); Hugging Face course material |
| 08 Advanced | Micikevicius et al., *Mixed Precision Training* (arXiv 1710.03740); Chen et al., *Training Deep Nets with Sublinear Memory Cost* (arXiv 1604.06174); the profiler recipe in the PyTorch tutorials |
| 09 Distributed | Goyal et al., *Accurate, Large Minibatch SGD* (arXiv 1706.02677); Rajbhandari et al., *ZeRO* (arXiv 1910.02054); Zhao et al., *PyTorch FSDP* (arXiv 2304.11277) |
| 10 Deployment | `torch.export` and ONNX docs; ONNX Runtime quantization docs; FastAPI testing guide |
| Whole module | Paszke et al., *PyTorch: An Imperative Style, High-Performance Deep Learning Library* (arXiv 1912.01703) |

### 11.3 Books and courses

- *Deep Learning with PyTorch*, Stevens, Antiga and Viehmann (Manning). Check which PyTorch version it targets before following code verbatim.
- *Dive into Deep Learning* (d2l.ai), free, with PyTorch code.
- The official PyTorch tutorials, worked through in the order of this module.

### 11.4 Reading real code

Practice (Level 5 outcome): pick one open-source PyTorch repository and answer these in writing.

1. Where are the model, loss, optimizer and data loader constructed?
2. How is the device handled, and is it device-agnostic?
3. Where do checkpoints get written, and what do they contain?
4. What would break if you changed the batch size, and what is the effective batch size?

### 11.5 Debugging cheat sheet

| Symptom | First check | Tool or fix |
|---|---|---|
| `RuntimeError: mat1 and mat2 shapes cannot be multiplied` | Print shapes at each layer | Forward hooks; `torchinfo`-style summary |
| `Expected all tensors on the same device` | Model vs inputs vs targets vs masks | `print(x.device)`; `.to(device)` assigned back |
| `Expected scalar type Long but found Float` | Target dtype for the loss | `CrossEntropyLoss` wants class indices as `long` |
| `view size is not compatible with input tensor's size and stride` | Non-contiguous tensor | `.reshape()` or `.contiguous().view()` |
| Loss is `NaN` | Inputs, LR, `log(0)`, `fp16` overflow | `torch.isfinite(x).all()`; `torch.autograd.set_detect_anomaly(True)` (slow; debugging only) |
| Loss never moves | Params in the optimizer, `requires_grad`, labels, `eval()` mode | Overfit one batch; print `sum(p.numel() for p in model.parameters() if p.requires_grad)` |
| `.grad` is `None` | Graph broken by `detach`, `.item()`, `.data` or NumPy | Walk `grad_fn` back from the loss |
| `one of the variables needed for gradient computation has been modified by an inplace operation` | In-place op on a saved tensor | Replace `x.relu_()` or `x += y` with out-of-place versions |
| Validation much worse than training | Leakage, augmentation mismatch, forgot `eval()` | Compare preprocessing; check the split |
| GPU utilization low | Data loader or CPU preprocessing | Time the loader alone; raise `num_workers`; `pin_memory` |
| CUDA error appears at the wrong line | Asynchronous launches | Run with `CUDA_LAUNCH_BLOCKING=1` |
| `CUDA out of memory` | Batch size, activations, retained graph | Smaller batch; AMP; checkpointing; `total += loss.item()` |
| Memory grows every iteration | Storing tensors that hold graphs | Log `.item()`; `torch.cuda.memory_summary()` |
| Timing looks impossibly fast | Missing `synchronize()` and warmup | Use the `timed` helper from Section 7.7 |
| `torch.compile` is slow or recompiles | Graph breaks, dynamic shapes | `TORCH_LOGS="graph_breaks,recompiles"`; measure after warmup |
| DDP hangs | Mismatched collectives, one rank crashed, unequal batches | `TORCH_DISTRIBUTED_DEBUG=DETAIL`, `NCCL_DEBUG=INFO` |
| DDP error about unused parameters | Parameters not used in the forward pass | Fix the model, or `find_unused_parameters=True` (costs speed) |
| State dict keys have a `module.` prefix | Saved the DDP wrapper | Save `model.module.state_dict()` |
| Different results on every run | Seeds, nondeterministic ops, worker seeds | `seed_everything`; deterministic algorithms; seeded `generator` |
| Exported model disagrees with PyTorch | `train()` mode left on, preprocessing, tolerances | `model.eval()` before export; parity test with explicit `rtol` and `atol` |

### 11.6 Glossary

| Term | Meaning |
|---|---|
| **Tensor** | Multi-dimensional array with dtype, shape, device and optional gradient tracking |
| **Storage** | The underlying memory block that one or more tensors view |
| **Stride** | Elements to skip in memory to move one step along a dimension |
| **View** | A tensor sharing storage with another; no data copied |
| **Contiguous** | Elements laid out in memory in row-major order matching the shape |
| **Broadcasting** | Implicit expansion of size-1 dimensions to make shapes compatible |
| **Leaf tensor** | A tensor created directly by the user, not produced by a tracked operation |
| **`grad_fn`** | The backward node that computes gradients for the operation that created a tensor |
| **VJP** | Vector-Jacobian product, what reverse-mode autodiff computes per backward step |
| **Define-by-run** | The graph is built as the code executes, so Python control flow works |
| **Dispatcher** | Routes an operator call to the right kernel by device, dtype and active features |
| **Graph break** | A point where `torch.compile` cannot capture code and falls back to Python |
| **Logits** | Raw, unnormalized model outputs before softmax or sigmoid |
| **AMP** | Automatic mixed precision: lower-precision math where safe, `float32` where needed |
| **Loss scaling** | Scaling the loss up so small `float16` gradients don't underflow |
| **Gradient checkpointing** | Recomputing activations in the backward pass to save memory |
| **Gradient accumulation** | Summing gradients over several micro-batches before one optimizer step |
| **World size / rank** | Total processes in a job / one process's global ID |
| **All-reduce** | A collective that combines values across processes and returns the result to all |
| **DDP** | Data-parallel training with a full model replica per process and gradient all-reduce |
| **FSDP** | Training that shards parameters, gradients and optimizer state across processes |
| **`state_dict`** | An ordered mapping of parameter and buffer names to tensors |
| **Parity test** | A test showing an exported or reimplemented model matches the reference outputs |
| **p50 / p95 / p99** | Latency percentiles: the value below which 50%, 95% or 99% of requests fall |
| **Quantization** | Representing weights or activations with fewer bits to cut memory and latency |
| **Data leakage** | Information from validation or test data influencing training or preprocessing |

> **Tip:** PyTorch evolves quickly. If an API in this README behaves differently in your environment, check the docs for your installed version (`torch.__version__`).

*Happy learning, and happy debugging.* 🔥