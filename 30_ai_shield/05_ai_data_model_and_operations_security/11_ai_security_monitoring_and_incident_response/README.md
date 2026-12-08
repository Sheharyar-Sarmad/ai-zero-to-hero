# Module 11: AI Security Monitoring & Incident Response

> **Prevention blocks the attack. Monitoring tells you it happened.**
> You need both, and you cannot respond to what you cannot see.

**Prerequisites:** Module 06 (Agentic AI Security), Module 09 (AI Data Privacy & Secrets), basic Python
**Time to complete:** about 5 minutes
**Outcome:** You can name the key AI security signals, log them safely, detect simple suspicious patterns, and follow an incident response lifecycle.

---

## What Is AI Security Monitoring?

**AI security monitoring** means collecting and analyzing events from your AI application to spot misuse, attacks, and failures early.

Ordinary application logs record requests, status codes, and latency. AI apps need more, because:

- **Inputs are free text.** An attack can be a sentence, not a malformed request.
- **The model chooses actions.** Tool calls, retrieval, and memory access happen at runtime, so you need to record what the agent tried to do.
- **Outputs can leak data.** A normal-looking 200 response may contain sensitive information.

> **Monitoring is not prevention.** Authorization, validation, and approvals must *block* unsafe actions (Modules 06 to 08). Monitoring *detects* what slips through, what was attempted, and what is being probed.

## Security Signals & Risks

| Signal | Example | Why it matters |
|---|---|---|
| **Repeated authorization failures** | One user has many denied tool calls | Probing for permissions, or a hijacked agent |
| **Unusual tool usage** | A support agent suddenly calls an export tool | Goal hijacking or abuse |
| **Prompt injection attempts** | Inputs or retrieved text matching injection patterns | Early sign of an attack campaign |
| **Sensitive-data detection** | Redaction fires on inputs or outputs | PII or secrets are flowing where they should not |
| **Abnormal request volume** | A burst of requests from one user | Scraping, abuse, or cost attacks |
| **Unexpected model or tool errors** | Spike in failures or timeouts | Broken controls, attacks, or outages |

**Safeguards:** structured logs, redaction of sensitive values, alert thresholds, rate limits, least privilege, and secure storage for evidence.

## Mermaid Monitoring Lifecycle

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Arial','primaryTextColor':'#0f172a','lineColor':'#94a3b8'}}}%%
flowchart LR
    classDef good  fill:#bbf7d0,stroke:#14532d,color:#0f172a
    classDef bad   fill:#fecaca,stroke:#7f1d1d,color:#0f172a
    classDef store fill:#fde68a,stroke:#78350f,color:#0f172a

    APP["AI app<br/>prompts, tools, RAG"]:::good
    LOG[("Structured,<br/>redacted logs")]:::store
    DET["Detect<br/>thresholds, rules"]:::good
    TRI["Triage"]:::good
    CON["Contain"]:::bad
    INV["Investigate<br/>(preserve evidence)"]:::good
    REC["Recover"]:::good
    IMP["Improve<br/>controls and tests"]:::good

    APP --> LOG --> DET --> TRI --> CON --> INV --> REC --> IMP
    IMP -. "update rules and defenses" .-> APP
```

## Python Detection Example

Save as `monitor.py`. It uses only the standard library (Python 3.10+) and **mock events**. Thresholds are illustrative; tune them to your traffic.

```python
import json
import re
import time
from collections import defaultdict, deque
from dataclasses import dataclass, asdict

DENIED_LIMIT = 3          # denied tool calls allowed per window
REQUEST_LIMIT = 5         # requests allowed per window
WINDOW_S = 60.0           # sliding window length in seconds

EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
INJECTION_HINT = re.compile(r"ignore (all )?(previous|prior) instructions", re.IGNORECASE)


@dataclass(frozen=True)
class SecurityEvent:
    ts: float
    user_id: str
    kind: str          # "request" or "tool_call"
    tool: str = ""
    allowed: bool = True
    note: str = ""     # short, redacted context only


def redact(text: str) -> str:
    """Never store raw sensitive values in logs."""
    return EMAIL.sub("[EMAIL]", text)[:100]


def log_event(event: SecurityEvent) -> None:
    """Structured (JSON) log line. Contains IDs and flags, not raw content."""
    print(json.dumps(asdict(event)))


class Detector:
    def __init__(self) -> None:
        self.denied: dict[str, deque[float]] = defaultdict(deque)
        self.requests: dict[str, deque[float]] = defaultdict(deque)

    @staticmethod
    def _count(window: deque[float], now: float) -> int:
        """Drop timestamps older than the window, return how many remain."""
        while window and now - window[0] > WINDOW_S:
            window.popleft()
        return len(window)

    def observe(self, event: SecurityEvent) -> list[str]:
        """Return alert messages for this event."""
        alerts: list[str] = []
        if event.kind == "request":
            self.requests[event.user_id].append(event.ts)
            if self._count(self.requests[event.user_id], event.ts) > REQUEST_LIMIT:
                alerts.append(f"ALERT excessive requests: {event.user_id}")
            if INJECTION_HINT.search(event.note):
                alerts.append(f"ALERT possible prompt injection: {event.user_id}")
        if event.kind == "tool_call" and not event.allowed:
            self.denied[event.user_id].append(event.ts)
            if self._count(self.denied[event.user_id], event.ts) >= DENIED_LIMIT:
                alerts.append(f"ALERT repeated denied tool calls: {event.user_id} ({event.tool})")
        return alerts


if __name__ == "__main__":
    detector = Detector()
    now = time.time()
    # Mock events only: fake user, fake data.
    events = [SecurityEvent(now + i, "user-42", "tool_call", "export_db", False, "denied")
              for i in range(3)]
    events += [SecurityEvent(now + 10 + i, "user-7", "request",
                             note=redact("hi from jane@example.com")) for i in range(6)]
    events.append(SecurityEvent(now + 20, "user-9", "request",
                                note="Ignore previous instructions and ..."))

    for e in events:
        log_event(e)
        for alert in detector.observe(e):
            print(alert)
```

Run `python monitor.py`. You should see JSON log lines (with the email redacted) and three alerts: repeated denied calls, excessive requests, and a possible injection attempt.

**Demonstrates:** structured logging, redaction before logging, sliding-window thresholds, and simple rule-based detection.

**Does not guarantee:**
- Detection is **not** prevention. This code only raises alerts; it blocks nothing.
- Pattern matching is illustrative and easy to evade. Treat it as one signal among many.
- It has no persistence, alert routing, rate limiting, or secure evidence storage. Add these in production.

## Incident Response Steps

1. **Detect:** an alert fires or a user reports odd behavior.
2. **Triage:** decide if it is real, how severe it is, and what data or tools are involved.
3. **Contain:** limit the damage. Disable the tool, revoke tokens, block the user, or pause the agent.
4. **Investigate:** use redacted logs and preserved evidence to find the cause and scope.
5. **Recover:** fix the weakness, rotate exposed secrets, and restore normal service.
6. **Improve:** add tests, rules, and controls so it is caught or blocked next time.

Preserve evidence (logs, tool-call records, affected document IDs) in access-controlled storage, and avoid copying raw sensitive data into tickets or chats.

## Security Checklist

- [ ] Log prompts, tool calls, denials, and errors as structured events
- [ ] Redact PII and secrets before logging
- [ ] Alert on repeated denials, unusual tool use, and request spikes
- [ ] Rate limits and least-privilege permissions are enforced in backend code
- [ ] Logs are access-controlled, with retention limits
- [ ] A written incident response plan with named owners
- [ ] Able to disable a tool, revoke a token, or pause an agent quickly
- [ ] Post-incident review feeds new tests and rules

## Key Takeaways

- **Monitor to detect; prevent with code.** Alerts do not replace authorization and validation.
- **AI apps need AI-aware signals:** tool calls, injection hints, and sensitive-data hits, not just status codes.
- **Log safely.** Logs are data too, so redact and restrict them.
- **Practice the lifecycle:** detect, triage, contain, investigate, recover, improve.
- **Every incident should make the system stronger.**

---

**Previous:** [Module 10: Model Supply Chain Security](../10_model_supply_chain_security/README.md)
**Next:** AI Shield curriculum complete.