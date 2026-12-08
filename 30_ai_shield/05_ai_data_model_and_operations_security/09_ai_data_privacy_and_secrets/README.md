# Module 09: AI Data Privacy & Secrets

> **Anything you put in a prompt, a log, or a vector index can leak.**
> Handle sensitive data before it reaches the model, not after.

**Prerequisites:** Module 05 (RAG security), basic Python
**Time to complete:** about 5 minutes
**Outcome:** You can name the main data risks in AI apps and redact sensitive data before it reaches a prompt or a log.

---

## What Is AI Data Privacy & Secrets?

| Term | Meaning | AI example |
|---|---|---|
| **Data privacy** | Using personal data only in ways people expect and allow | A support bot should not reuse one customer's chat to answer another |
| **Data protection** | The technical and organizational controls that keep data safe | Encryption, access control, retention limits |
| **Data minimization** | Collecting and sending only what the task needs | Send "order shipped?" to the LLM, not the customer's full profile |
| **Secrets management** | Storing credentials (API keys, tokens, passwords) outside code and prompts | Keys in a secret manager or environment variable, never in a prompt |

## Sensitive Data & Common Risks

**Sensitive data** includes personal data (names, emails, phone numbers, IDs), health and financial records, confidential business data, and secrets.

| Risk | What happens | Mitigation |
|---|---|---|
| **PII leakage** | Personal data is sent to a model or appears in answers | Redact and minimize before sending |
| **Secrets in prompts or logs** | Keys pasted into prompts end up in provider logs or your own logs | Secret manager; safe logging; redact input |
| **Excessive retention** | Chats, prompts, and embeddings are kept forever | Retention limits and deletion on request |
| **Training-data exposure** | Private data used for training or fine-tuning can be memorized and repeated | Exclude sensitive data; check provider data-use terms |
| **Cross-user leakage** | RAG or agent memory returns one user's data to another | Per-user authorization and scoped memory (see Module 05) |

**Core mitigations:** redaction, least privilege, access control, encryption in transit and at rest, retention limits, safe logging, and per-user authorization enforced in backend code.

## Mermaid Security Flow

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Arial','primaryTextColor':'#0f172a','lineColor':'#94a3b8'}}}%%
flowchart LR
    classDef bad   fill:#fecaca,stroke:#7f1d1d,color:#0f172a
    classDef good  fill:#bbf7d0,stroke:#14532d,color:#0f172a
    classDef model fill:#ddd6fe,stroke:#4c1d95,color:#0f172a
    classDef store fill:#fde68a,stroke:#78350f,color:#0f172a

    U["User input<br/>(may contain PII, secrets)"]:::bad
    subgraph BACKEND["TRUSTED BACKEND"]
        AU["Authenticate<br/>and authorize"]:::good
        MIN["Minimize and<br/>redact"]:::good
        LOG["Safe log<br/>(redacted, no secrets)"]:::good
    end
    SM[("Secret manager<br/>keys never enter prompts")]:::store
    LLM["LLM provider"]:::model
    ST[("Encrypted storage<br/>retention limit")]:::store

    U --> AU --> MIN --> LLM
    MIN --> LOG --> ST
    SM -. "keys used by backend only" .-> LLM
```

## Python Example

Save as `safe_prompt.py`. It uses only the standard library (Python 3.10+) and mock data. The patterns are **illustrative**.

```python
import logging
import os
import re

log = logging.getLogger("safe_prompt")

# Illustrative patterns only. They will miss many formats and secrets.
PATTERNS: dict[str, re.Pattern[str]] = {
    "EMAIL": re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    "API_KEY": re.compile(r"\b(?:sk|key|tok)[-_][A-Za-z0-9_-]{16,}\b"),
    "PHONE": re.compile(r"\+?\d[\d \-]{8,}\d"),
}
MAX_INPUT_CHARS = 2_000


def redact(text: str) -> str:
    """Replace sensitive-looking values with placeholders like [EMAIL]."""
    for label, pattern in PATTERNS.items():
        text = pattern.sub(f"[{label}]", text)
    return text


def prepare_for_llm(user_input: str) -> str:
    """Trim to a size limit, then redact, before anything leaves the backend."""
    return redact(user_input.strip()[:MAX_INPUT_CHARS])


def get_api_key() -> str:
    """Secrets come from the environment (or a secret manager), never from prompts."""
    key = os.environ.get("LLM_API_KEY")
    if not key:
        raise RuntimeError("LLM_API_KEY is not set")
    return key


def build_messages(user_input: str) -> list[dict[str, str]]:
    """The prompt contains only redacted text. The API key is NOT included."""
    return [
        {"role": "system", "content": "You are a support assistant."},
        {"role": "user", "content": prepare_for_llm(user_input)},
    ]


def safe_log(event: str, text: str) -> None:
    """Log redacted text and its length, never the raw input."""
    log.info("%s len=%d text=%s", event, len(text), redact(text)[:100])


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    # Mock data only: fake email, fake key, fake phone number.
    raw = ("Hi, I'm jane.doe@example.com, call me on +1 555 010 0199. "
           "My key is sk-FAKEKEY1234567890abcdef, please debug it.")
    safe_log("incoming", raw)
    messages = build_messages(raw)
    print(messages[1]["content"])
    assert "jane.doe" not in messages[1]["content"]
    assert "FAKEKEY" not in messages[1]["content"]
    print("Redaction checks passed.")
```

Run `python safe_prompt.py`. The output should show `[EMAIL]`, `[PHONE]`, and `[API_KEY]` in place of the original values.

**Demonstrates:** input size limit, redaction before the prompt, redacted logging, and a key loaded from the environment and kept out of messages.

**Does not guarantee:**
- Regex patterns are illustrative. They cannot detect every secret or every kind of sensitive data (names, addresses, and free-text secrets slip through). Use dedicated PII and secret scanners as an extra layer.
- It does not provide encryption, retention, access control, or per-user authorization. Those belong in your storage and backend layers.
- Redaction can reduce answer quality when the model needs the removed detail. Decide what to keep on purpose.

## Security Checklist

- [ ] Send the model only the data the task needs
- [ ] Redact PII and secrets before prompts and before logging
- [ ] Keep keys in a secret manager or environment, never in code, prompts, or logs
- [ ] Rotate keys, and use scoped, least-privilege credentials
- [ ] Encrypt data in transit and at rest
- [ ] Set retention limits for chats, logs, and embeddings, and support deletion
- [ ] Enforce per-user authorization for RAG and agent memory
- [ ] Check provider terms on training and data retention

## Key Takeaways

- **Minimize first:** data you never send cannot leak.
- **Secrets never belong in prompts or logs.** Backend code holds them.
- **Redaction helps but is imperfect.** Treat it as one layer.
- **Memory and RAG need per-user authorization,** or one user's data reaches another.
- **Retention is a risk.** Keep data only as long as you need it.

---

**Previous:** [Module 08: MCP Security](../../04_mcp_security/README.md)
**Next:** [Module 10: Model Supply Chain Security](../10_model_supply_chain_security/README.md)