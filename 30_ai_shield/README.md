# 30. AI Shield: AI Security for Engineers

> You already know how to **build** LLM apps, RAG pipelines, and agents.
> AI Shield teaches you how they **break**, and how to defend them with code, not hope.

**Audience:** AI engineers who have not studied security before
**Difficulty:** Beginner to Intermediate
**Format:** 11 short modules, each with diagrams, hands-on Python, a checklist, and key takeaways
**Outcome:** You can threat-model an AI feature, then secure its prompts, retrieval, agents, tools, MCP servers, data, models, and operations.

---

## Table of Contents

1. [The Big Idea](#the-big-idea)
2. [Learning Path](#learning-path)
3. [Course Map](#course-map)
4. [Folder Structure](#folder-structure)
5. [How to Use This Section](#how-to-use-this-section)
6. [Setup for the Code Examples](#setup-for-the-code-examples)
7. [Principles You Will See Everywhere](#principles-you-will-see-everywhere)
8. [Start Here](#start-here)

---

## The Big Idea

In traditional software, **code** and **data** travel through separate channels. In an LLM, your instructions, the user's message, retrieved documents, and tool outputs arrive as **one stream of text**. The model cannot reliably tell them apart.

So AI security is not about writing a perfect prompt. It is about **building boundaries around the model, in code**:

- The model **proposes**. Trusted backend code **decides**.
- Everything the model reads is **untrusted**.
- Assume some attacks will succeed, and **limit the damage**.

---

## Learning Path

| # | Module | Focus | Link |
|---|---|---|---|
| **01** | AI Threat Modeling | OWASP LLM Top 10, MITRE ATLAS, NIST AI RMF | [Open](01_ai_security_foundation/01_threat_modeling/README.md) |
| **02** | LLM Internals & Security Fundamentals | Tokens, context windows, trust boundaries, why injection is different | [Open](01_ai_security_foundation/02_llm_evaluation_and_testing/README.md) |
| **03** | Guardrails & Prompt Injection | Direct and indirect injection, jailbreaks, input, output, and execution rails | [Open](01_ai_security_foundation/03_guardrails_and_injections/README.md) |
| **04** | RAG Architecture & Retrieval Engineering | The RAG pipeline you will later secure | [Open](02_rag_engineering_and_evaluation/04_rag_architecture_and_retrieval/README.md) |
| **05** | RAG & Vector Database Security | Poisoning, tenant isolation, access control, leakage | [Open](02_rag_engineering_and_evaluation/05_rag_and_vector_database_security/README.md) |
| **06** | Agentic AI Security | Goal hijacking, step limits, approvals, LangGraph | [Open](03_agentic_ai_security/06_agent_security/README.md) |
| **07** | Agent Tools & Permissions | Tool allowlists, strict schemas, confused deputy | [Open](03_agentic_ai_security/07_agent_tools_and_permissions/README.md) |
| **08** | MCP Security | Malicious servers, tool poisoning, server-side authorization | [Open](04_mcp_security/README.md) |
| **09** | AI Data Privacy & Secrets | PII redaction, secrets, retention, safe logging | [Open](05_ai_data_model_and_operations_security/09_ai_data_privacy_and_secrets/README.md) |
| **10** | Model Supply Chain Security | Checksums, unsafe formats, dependencies, provenance | [Open](05_ai_data_model_and_operations_security/10_model_supply_chain_security/README.md) |
| **11** | AI Security Monitoring & Incident Response | Detection, alerting, incident lifecycle | [Open](05_ai_data_model_and_operations_security/11_ai_security_monitoring_and_incident_response/README.md) |

---

## Course Map

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Arial','primaryTextColor':'#0f172a','lineColor':'#94a3b8'}}}%%
flowchart TB
    classDef f1 fill:#bfdbfe,stroke:#1e3a8a,color:#0f172a
    classDef f2 fill:#bbf7d0,stroke:#14532d,color:#0f172a
    classDef f3 fill:#fde68a,stroke:#78350f,color:#0f172a
    classDef f4 fill:#ddd6fe,stroke:#4c1d95,color:#0f172a
    classDef f5 fill:#fecaca,stroke:#7f1d1d,color:#0f172a

    subgraph S1["1. FOUNDATION"]
        M1["01 Threat Modeling"]:::f1
        M2["02 LLM Internals"]:::f1
        M3["03 Guardrails and Injection"]:::f1
        M1 --> M2 --> M3
    end
    subgraph S2["2. RAG"]
        M4["04 RAG Architecture"]:::f2
        M5["05 RAG and Vector DB Security"]:::f2
        M4 --> M5
    end
    subgraph S3["3. AGENTS"]
        M6["06 Agent Security"]:::f3
        M7["07 Tools and Permissions"]:::f3
        M6 --> M7
    end
    subgraph S4["4. MCP"]
        M8["08 MCP Security"]:::f4
    end
    subgraph S5["5. DATA, MODEL, OPERATIONS"]
        M9["09 Data Privacy and Secrets"]:::f5
        M10["10 Model Supply Chain"]:::f5
        M11["11 Monitoring and Incident Response"]:::f5
        M9 --> M10 --> M11
    end

    S1 --> S2 --> S3 --> S4 --> S5
```

---

## Folder Structure

```text
30_ai_shield/
├── README.md
├── 01_ai_security_foundation/
│   ├── 01_threat_modeling/
│   ├── 02_llm_evaluation_and_testing/        # Module 02: LLM Internals & Security Fundamentals
│   └── 03_guardrails_and_injections/
├── 02_rag_engineering_and_evaluation/
│   ├── 04_rag_architecture_and_retrieval/
│   └── 05_rag_and_vector_database_security/
├── 03_agentic_ai_security/
│   ├── 06_agent_security/
│   └── 07_agent_tools_and_permissions/
├── 04_mcp_security/                          # Module 08 (README only)
└── 05_ai_data_model_and_operations_security/
    ├── 09_ai_data_privacy_and_secrets/
    ├── 10_model_supply_chain_security/
    └── 11_ai_security_monitoring_and_incident_response/
```

Each module folder contains one `README.md`.

---

## How to Use This Section

1. **Go in order.** Later modules assume the vocabulary of earlier ones (trust boundaries, least privilege, indirect injection).
2. **Read, then run.** Modules 05 to 11 include small Python examples with mock data. Run them and try to break them.
3. **Use the checklist.** Each module ends with a short security checklist. Reuse it on your own projects.
4. **Time budget:** Modules 01 to 05 take longer (35 to 90 minutes each). Modules 06 to 11 are about **5 minutes each**.

**Prerequisites:** Python, basic LLM API usage, and the earlier sections on GenAI, agentic AI, and MCP in this repository.

---

## Setup for the Code Examples

| Modules | Needs |
|---|---|
| 05, 09, 10, 11 | Python 3.10+, standard library only |
| 05 (optional API) | `pip install fastapi uvicorn` |
| 06, 07 | `pip install langgraph langchain-core pydantic` |
| 08 | `pip install "mcp[cli]"` |

No API keys, cloud accounts, or real data are required. All examples use **simulated tools and mock data**.

> Library APIs (LangGraph, MCP SDK) change over time. If an import fails, check the current official documentation.

---

## Principles You Will See Everywhere

| Principle | Meaning |
|---|---|
| **The model proposes, code decides** | Authorization lives in trusted backend code, never in the LLM |
| **Treat all context as untrusted** | Documents, web pages, tool output, and other agents can carry instructions |
| **Least privilege** | Give each tool, user, and key only what the task needs |
| **Validate everything** | Strict schemas on inputs, checks on outputs |
| **Human approval for sensitive actions** | Default deny when in doubt |
| **Defense in depth** | No single prompt, filter, or classifier is enough |
| **Detect and respond** | Monitoring does not replace prevention, but you need both |

---

## Start Here

**Begin with** [Module 01: AI Threat Modeling](01_ai_security_foundation/01_threat_modeling/README.md).

> **Labs:** TODO (add the labs folder link once its path is finalized).