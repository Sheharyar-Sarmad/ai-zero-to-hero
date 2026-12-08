# Module 08: MCP Security

> **MCP lets an agent plug into outside tools and data.**
> Every plug is a new trust decision: who runs it, what it can do, and what it sends back.

**Prerequisites:** Module 07 (Agent Tools & Permissions), basic Python
**Time to complete:** about 5 minutes
**Outcome:** You can name the main MCP risks and build a small MCP server that validates input and checks permissions.

---

## MCP Fundamentals Revision

| Term | Meaning |
|---|---|
| **MCP** | Model Context Protocol: an open standard for connecting AI apps to tools and data |
| **Host** | The AI app the user runs (a chat app or IDE). It owns the LLM and the user's trust decisions |
| **Client** | A connector inside the host. It keeps one connection to one server |
| **Server** | A program that exposes capabilities to clients |
| **Tools** | Functions that **perform actions** (search, send, write) |
| **Resources** | Read-only **data and context** (files, records) |
| **Prompts** | Reusable **prompt templates** a server offers |
| **JSON-RPC** | The message format: requests and responses encoded as JSON |
| **Transport** | How messages travel: `stdio` (local process) or HTTP-based transports (remote) |

## MCP Security Risks

| Risk | What happens | Mitigation |
|---|---|---|
| **Malicious or compromised server** | A server you installed acts against you | Install only vetted servers; pin versions; run them sandboxed |
| **Tool poisoning** | A tool description hides instructions for the model | Review descriptions; treat them as untrusted text |
| **Excessive permissions** | A server holds more access than it needs | Least privilege; narrow, single-purpose tools |
| **Unauthorized resource access** | A user reads data they should not | Per-user checks on the server |
| **Unsafe arguments and side effects** | Crafted inputs trigger harmful actions | Strict schemas; approval for sensitive actions |
| **Credential and token exposure** | Secrets leak via config, logs, or output | Secret manager; scoped, short-lived tokens; never in prompts |
| **Untrusted server output** | Results carry injected instructions | Treat output as data; truncate and label it |

## Secure MCP Workflow

```mermaid
%%{init: {'theme':'base','themeVariables':{'fontFamily':'Arial','primaryTextColor':'#0f172a','lineColor':'#94a3b8'}}}%%
flowchart LR
    classDef model fill:#ddd6fe,stroke:#4c1d95,color:#0f172a
    classDef good  fill:#bbf7d0,stroke:#14532d,color:#0f172a
    classDef bad   fill:#fecaca,stroke:#7f1d1d,color:#0f172a

    U["User"]:::good
    subgraph HOST["MCP HOST"]
        L["LLM<br/>proposes only,<br/>grants nothing"]:::model
        C["MCP Client<br/>approval for<br/>sensitive actions"]:::good
    end
    subgraph SRV["MCP SERVER (trusted code)"]
        AU["1. Authenticate"]:::good
        AZ["2. Authorize"]:::good
        VA["3. Validate input"]:::good
        TR["Tool or Resource"]:::good
    end
    OUT["Output<br/>(untrusted data)"]:::bad

    U --> L --> C -->|"JSON-RPC over transport"| AU --> AZ --> VA --> TR --> OUT --> C
    AZ -. "denied" .-> C
```

## Secure MCP Server (Python)

Install: `pip install "mcp[cli]"` (Python 3.10+). Save as `secure_mcp_server.py`. It uses `FastMCP` from the official SDK, a mock document list, and no secrets.

```python
from typing import Annotated

from mcp.server.fastmcp import FastMCP
from pydantic import Field

import os

mcp = FastMCP("secure-docs")

# Mock data. Each document needs one permission.
DOCS: list[dict[str, str]] = [
    {"title": "Refund policy", "text": "Refunds within 14 days.", "perm": "docs:read"},
    {"title": "Salary bands", "text": "L5 band is confidential.", "perm": "docs:hr"},
]


def caller_permissions() -> set[str]:
    """Trusted context. For a local stdio server, the host or launcher sets this
    environment variable. The LLM can never change it. For remote servers, derive
    permissions from a verified token (OAuth), not from tool arguments."""
    return set(filter(None, os.environ.get("MCP_PERMISSIONS", "").split(",")))


@mcp.tool()
def search_docs(
    query: Annotated[str, Field(min_length=1, max_length=100, pattern=r"^[\w \-]+$")],
) -> str:
    """Search the mock document collection by keyword. Read-only."""
    perms = caller_permissions()
    if "docs:read" not in perms:                       # authorization in code
        raise ValueError("Permission denied")
    hits = [d for d in DOCS
            if d["perm"] in perms and query.lower() in (d["title"] + d["text"]).lower()]
    if not hits:
        return "No results."
    return "\n".join(f"- {d['title']}: {d['text']}" for d in hits[:3])  # bounded output


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Try it with the SDK's own client. Save as `try_client.py`:

```python
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def call(perms: str, query: str) -> None:
    params = StdioServerParameters(
        command="python", args=["secure_mcp_server.py"], env={"MCP_PERMISSIONS": perms})
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            result = await session.call_tool("search_docs", {"query": query})
            print(f"perms={perms!r:22} query={query!r:12} error={result.isError}",
                  "->", result.content[0].text)


async def main() -> None:
    await call("docs:read", "refund")           # allowed
    await call("", "refund")                    # denied: no permission
    await call("docs:read", "salary")           # no hit: HR doc is hidden
    await call("docs:read,docs:hr", "salary")   # allowed
    await call("docs:read", "x; DROP TABLE")    # rejected by the schema

asyncio.run(main())
```

Run `python try_client.py`. Cases 2 and 5 should return errors.

**Protects against:** malformed or oversized input (schema), unauthorized calls and document access (server-side checks), and unbounded output.

**Does not guarantee:**
- The SDK does **not** provide authentication or authorization for you. You must add them, for example with OAuth-verified tokens on remote servers.
- Environment-variable identity is only suitable for local demos.
- No approval prompts (the host handles those), rate limits, audit logging, or sandboxing.
- This does not defend against a malicious server. It shows how to write a safer one.
- I have not run this code against the current SDK. Verify imports against the official MCP Python SDK docs.

## Security Checklist

- [ ] Servers vetted, version-pinned, and sandboxed
- [ ] Tool descriptions reviewed; treated as untrusted text
- [ ] Identity verified server-side; permissions never come from the LLM
- [ ] Strict schemas on every tool argument
- [ ] Human approval for sensitive actions in the host
- [ ] Tokens scoped, short-lived, and kept out of prompts and logs
- [ ] Server output treated as untrusted data

## Key Takeaways

- **Tools act, resources inform, prompts template.** Each needs its own controls.
- **The LLM proposes; the host and server decide.**
- **Enforce authentication and authorization in server code.** The SDK does not do it for you.
- **Validate every argument,** and treat descriptions and outputs as untrusted.
- **Least privilege and approvals** limit the damage when something is compromised.

---

**Previous:** [Module 07: Agent Tools & Permissions](../03_agentic_ai_security/07_agent_tools_and_permissions/README.md)
**Next:** [Module 09: AI Data Privacy & Secrets](../05_ai_data_and_model_security/README.md)