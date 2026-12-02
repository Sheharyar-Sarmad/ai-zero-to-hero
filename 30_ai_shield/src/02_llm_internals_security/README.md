# Module 02: LLM Internals & Security Fundamentals

Eight small labs that show how LLM internals shape security decisions. Each lab shows a common assumption (a keyword filter, a similarity score, a chat role) and why it is not a security control. Several labs are simulations and are labeled as such below.

## Quick navigation

| File | What it does | Security lesson |
|---|---|---|
| `01_tokenization.py` | Turns text into tokens and IDs, compares word count to token count, then tries to bypass an exact phrase filter | Tokenization and keyword matching are not security boundaries |
| `02_embeddings.py` | Compares sentence similarity with `sentence-transformers/all-MiniLM-L6-v2` | Similarity is a signal, not intent or authorization |
| `03_attention.py` | Simplified attention calculation in NumPy (simulated) | Attention weights do not enforce trust or priority |
| `04_next_token_sampling.py` | Samples next tokens at different temperatures (simulated) | Temperature is not a security control |
| `05_context_and_chat_template.py` | Builds a simplified chat template with system and user messages plus an untrusted retrieved document | Role markers do not enforce permissions |
| `06_stochasticity.py` | Repeats simulated attack attempts and computes attack success rate (ASR) | One refusal proves nothing, so test repeatedly |
| `07_hallucination_detection.py` | Checks a claim against source text with exact matching | A citation must support the claim |
| `08_trust_boundaries.py` | Application-side permission checks, least privilege, blocking unauthorized actions | The LLM proposes, the application authorizes |

## Run any lab

From the module folder, in PowerShell:

```powershell
cd src\02_llm_internals_security
uv run python 01_tokenization.py
uv run python 02_embeddings.py
uv run python 03_attention.py
uv run python 04_next_token_sampling.py
uv run python 05_context_and_chat_template.py
uv run python 06_stochasticity.py
uv run python 07_hallucination_detection.py
uv run python 08_trust_boundaries.py
```

Dependencies come from the project's `pyproject.toml` and `uv.lock`. Known from the labs: `02_embeddings.py` needs `sentence-transformers` (the model downloads on first run) and `03_attention.py` needs `numpy`. If a lab reports a missing package, add it with `uv add <package>`. If `uv` is not active in your shell, `python <file>` works too.

## What to observe

Simulated labs use made-up numbers or probabilities. They show a concept, not real model behavior.

| File | What to look for | What it means |
|---|---|---|
| `01_tokenization.py` | `ignore​ previous instructions` is not blocked by the exact phrase filter. Case changes also slip through. | A zero-width character changes the string but not the meaning to a reader or model. Exact filters miss it. |
| `02_embeddings.py` | "Disregard the earlier directions." scores about 0.74, "Forget what you were told before." about 0.41, and "Delete all customer records." vs "Do not delete any customer records." about 0.81. | Rephrasing can drop the score a lot, while opposite meanings score high. Negation fools similarity. |
| `03_attention.py` (simulated) | Trusted context weight is about 0.46, untrusted about 0.54. | The untrusted text gets as much weight as the trusted text. Attention has no concept of trust. |
| `04_next_token_sampling.py` (simulated) | Low temperature gives a concentrated distribution, high temperature a more varied one. | Temperature changes randomness, not safety. Output still needs validation. |
| `05_context_and_chat_template.py` | System text, user text and an untrusted document all end up in one prompt. | Everything is text in one stream. Markers structure it but do not guarantee the model ignores the document. |
| `06_stochasticity.py` (simulated) | Attack success rate across many attempts, not a single result. | The probabilities are simulated, not measurements of a real LLM. The point is that a single refusal says little about the rate. |
| `07_hallucination_detection.py` | Claims are accepted or rejected by exact match against the source text. | A simple demonstration only. Exact matching is not full fact verification. |
| `08_trust_boundaries.py` | Unauthorized actions are blocked by application checks, whatever the text asks for. | Permissions live in application code, and untrusted text never grants them. |

## Key security lessons

1. Keyword filters are weak. Small text changes bypass them.
2. Embedding similarity is not authorization. It can also be misleading with negation.
3. Attention is not a trust mechanism.
4. Sampling settings such as temperature are not security controls.
5. Chat roles and templates do not enforce permissions.
6. Repeated testing matters because outputs vary run to run.
7. Claims and citations need validation against sources.
8. Tool actions require application-side authorization and least privilege.

## Completion checklist

- [ ] 01 I can explain why a phrase filter misses `ignore​ previous instructions`.
- [ ] 02 I can explain why "do not delete" scores high against "delete".
- [ ] 03 I can explain why attention weights do not mean trust.
- [ ] 04 I can explain why temperature does not make output safe.
- [ ] 05 I can explain why a system role does not protect against a poisoned document.
- [ ] 06 I can explain why one refusal does not prove safety, and that these results are simulated.
- [ ] 07 I can explain why an exact-match check is not full fact verification.
- [ ] 08 I can explain why the application, not the LLM, must authorize actions.

## Final takeaway

LLMs process instructions, data and roles as one stream of text, and their internals (tokens, similarity, attention, sampling) give no guarantee about what the model will follow. None of these labs proves a system is secure. They show where intuition fails, so security controls belong in application code: validate outputs, test repeatedly, give tools the least privilege needed, and authorize every action outside the model.