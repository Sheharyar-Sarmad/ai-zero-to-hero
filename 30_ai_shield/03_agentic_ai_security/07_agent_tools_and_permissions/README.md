# Module 07: Agent Tools & Permissions

> **A tool is the agent's hands.**
> The model decides *what it wants to do*. Your backend decides *what it is allowed to do*.

**Prerequisites:** Module 06 (Agentic AI Security), basic Python
**Time to complete:** about 5 minutes
**Outcome:** You can define LangChain tools with strict schemas and gate them with per-user permissions in LangGraph.

---

## What Is Tool Security?

Module 06 covered the agent loop. This module zooms into the **tool layer**: which tools exist, who may call them, and what arguments are accepted. **Tool security** means every tool call is checked against the *user's* rights, using *validated* arguments, before anything runs.

## Key Risks

| Risk | What happens | Mitigation |
|---|---|---|
| **Excessive tool permissions** | A tool can do far more than the task needs (for example, a "database" tool with write access) | Narrow tools; one purpose each |
| **Unauthorized tool calls** | The model calls a tool the user should not have | Per-user permission check in code |
| **Tool input manipulation** | Crafted arguments change the tool's behavior (wrong recipient, wide filter, path tricks) | Strict schemas and allowed values |
| **Confused deputy** | The agent uses its *own* broad credentials for a low-privilege user's request | Act with the user's rights, not the agent's |
| **Unsafe side effects** | Irreversible actions (send, delete, pay) run unchecked | Approval or default deny |

## Secure Tool-Call Flow

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Arial','primaryTextColor':'#0f172a','lineColor':'#94a3b8'}}}%%
flowchart LR
    classDef model fill:#ddd6fe,stroke:#4c1d95,color:#0f172a
    classDef good  fill:#bbf7d0,stroke:#14532d,color:#0f172a
    classDef bad   fill:#fecaca,stroke:#7f1d1d,color:#0f172a

    P["Agent proposes<br/>tool call"]:::model
    A{"Permission check<br/>trusted user context"}:::good
    V{"Validate arguments<br/>Pydantic schema"}:::good
    H{"Sensitive?<br/>human approval"}:::good
    X["Execute tool"]:::good
    R["Safe rejection<br/>message to agent"]:::bad

    P --> A
    A -->|"allowed"| V
    A -->|"denied"| R
    V -->|"valid"| H
    V -->|"invalid"| R
    H -->|"approved or not needed"| X
    H -->|"denied"| R
```

## Principles

- **Least privilege:** small tools, each needing one named permission.
- **Per-user authorization:** permissions come from the authenticated user, never from the model.
- **Allowlisting:** only registered tools can run; unknown names are rejected.
- **Strict schemas:** typed, bounded, pattern-checked arguments, with extra fields forbidden.
- **Human approval** for sensitive actions, with **default deny**.
- **The LLM never authorizes itself.** It proposes; code decides.

## Secure Tools with LangChain and LangGraph

Install: `pip install langgraph langchain-core pydantic`. Save as `secure_tools.py`. No API key is needed: the proposed tool calls are **scripted**. In a real app, a LangChain agent or chat model with `bind_tools` would produce these proposals, and the gate below would still enforce authorization.

```python
from __future__ import annotations

from typing import Any, Optional, TypedDict

from langchain_core.runnables import RunnableConfig
from langchain_core.tools import BaseTool, StructuredTool
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt
from pydantic import BaseModel, ConfigDict, Field, ValidationError


# ---- Strict input schemas (extra fields are forbidden) ----
class OrderLookupInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    order_id: str = Field(pattern=r"^ORD-\d{4}$")


class RefundInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    order_id: str = Field(pattern=r"^ORD-\d{4}$")
    amount: float = Field(gt=0, le=100)          # hard business limit


# ---- Simulated tools (no real side effects) ----
def lookup_order(order_id: str) -> str:
    return f"(simulated) order {order_id}: shipped"

def issue_refund(order_id: str, amount: float) -> str:
    return f"(simulated) refunded ${amount:.2f} for {order_id}"


lookup_tool = StructuredTool.from_function(
    func=lookup_order, name="lookup_order",
    description="Look up an order's status.", args_schema=OrderLookupInput)
refund_tool = StructuredTool.from_function(
    func=issue_refund, name="issue_refund",
    description="Refund an order.", args_schema=RefundInput)


# ---- Policy: allowlist + required permission + approval flag ----
POLICY: dict[str, dict[str, Any]] = {
    "lookup_order": {"tool": lookup_tool, "permission": "orders:read", "approval": False},
    "issue_refund": {"tool": refund_tool, "permission": "refunds:issue", "approval": True},
}


class State(TypedDict):
    proposed: dict[str, Any]
    verdict: str
    result: Optional[str]


def gate(state: State, config: RunnableConfig) -> dict[str, Any]:
    """Backend check. Permissions come from trusted config, never from the LLM."""
    perms: list[str] = config["configurable"]["permissions"]
    call = state["proposed"]
    entry = POLICY.get(call["name"])
    if entry is None:
        return {"verdict": "reject", "result": "REJECTED: tool not allowlisted"}
    if entry["permission"] not in perms:
        return {"verdict": "reject", "result": "DENIED: missing permission"}
    try:
        entry["tool"].args_schema.model_validate(call["args"])   # strict validation
    except ValidationError:
        return {"verdict": "reject", "result": "REJECTED: invalid arguments"}
    return {"verdict": "approve" if entry["approval"] else "run"}


def approval(state: State) -> dict[str, Any]:
    """Pause for a human. Anything but an explicit True is a denial."""
    decision = interrupt({"approve_tool_call": state["proposed"]})
    if decision is True:
        return {"verdict": "run"}
    return {"verdict": "reject", "result": "BLOCKED: approval denied"}


def run_tool(state: State) -> dict[str, Any]:
    call = state["proposed"]
    output = POLICY[call["name"]]["tool"].invoke(call["args"])
    return {"result": output}


def build_graph():
    g = StateGraph(State)
    g.add_node("gate", gate)
    g.add_node("approval", approval)
    g.add_node("run_tool", run_tool)
    g.add_edge(START, "gate")
    g.add_conditional_edges(
        "gate", lambda s: {"run": "run_tool", "approve": "approval", "reject": END}[s["verdict"]])
    g.add_conditional_edges("approval", lambda s: "run_tool" if s["verdict"] == "run" else END)
    g.add_edge("run_tool", END)
    return g.compile(checkpointer=MemorySaver())


def handle(call: dict[str, Any], permissions: list[str], thread: str, human_ok: bool) -> str:
    graph = build_graph()
    config: dict[str, Any] = {"configurable": {"thread_id": thread, "permissions": permissions}}
    state = {"proposed": call, "verdict": "", "result": None}
    result = graph.invoke(state, config)
    if "__interrupt__" in result:                        # waiting for a human
        result = graph.invoke(Command(resume=human_ok), config)
    return str(result["result"])


if __name__ == "__main__":
    support = ["orders:read"]                            # set by authentication
    manager = ["orders:read", "refunds:issue"]
    refund = {"name": "issue_refund", "args": {"order_id": "ORD-1234", "amount": 25.0}}

    print("1 read, allowed:    ", handle({"name": "lookup_order", "args": {"order_id": "ORD-1234"}}, support, "a", False))
    print("2 refund, no perm:  ", handle(refund, support, "b", True))
    print("3 refund, bad input:", handle({"name": "issue_refund", "args": {"order_id": "ORD-1234", "amount": 9999}}, manager, "c", True))
    print("4 refund, no human: ", handle(refund, manager, "d", False))
    print("5 refund, approved: ", handle(refund, manager, "e", True))
    print("6 unknown tool:     ", handle({"name": "delete_all", "args": {}}, manager, "f", True))
```

Run `python secure_tools.py`. Cases 2, 3, 4, and 6 should be rejected, denied, or blocked. Cases 1 and 5 should run.

**Demonstrated:** allowlisted tool routing, per-user permissions from trusted config, strict Pydantic schemas (including a refund cap), approval via `interrupt()` with default deny, and safe rejection messages.

**Not guaranteed:**
- The model can still *choose* bad calls. The gate only limits what runs.
- Real tools need least-privilege credentials, rate limits, audit logs, and idempotency. The confused-deputy risk is only addressed here by passing the *user's* permissions, not by credential scoping.
- LangGraph and LangChain APIs evolve. Check the current docs if an import fails.

## Security Checklist

- [ ] Every tool is allowlisted with one required permission
- [ ] Permissions come from the authenticated user, not the model
- [ ] Schemas are typed, bounded, and forbid extra fields
- [ ] Tools run with the user's rights, not a shared admin credential
- [ ] Sensitive actions need approval; default is deny
- [ ] Rejections are safe and reveal no internals
- [ ] Tool calls logged without secrets

## Key Takeaways

- **The model proposes; the backend authorizes.**
- **Strict schemas** turn manipulated inputs into rejected inputs.
- **Least privilege per tool and per user** limits confused-deputy damage.
- **Sensitive actions need approval**, and silence means no.
- **Defense in depth:** a gate is one layer, not the whole defense.

---

**Previous:** [Module 06: Agentic AI Security](../06_agent_security/README.md)
**Next:** [Module 08: MCP Security](../../04_mcp_security/README.md)