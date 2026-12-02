# AI Threat Modeling Engine

Generates a threat model for an AI-enabled system by combining three frameworks from the Module 01 README:

- NIST AI RMF for the process (govern, map, measure, manage)
- MITRE ATLAS for the attacker's path
- OWASP LLM Top 10 (2026) for the named risk

## Files

| File | Purpose |
|---|---|
| `01_models.py` | Pydantic data models: Asset, Threat, AttackPath, RiskAssessment, Mitigation, ThreatModel |
| `02_threat_model.py` | Asks an LLM for a draft, validates it, scores it, and writes the reports |

## Setup

```powershell
uv add pydantic groq python-dotenv
```

Create a `.env` file:

```dotenv
GROQ_API_KEY=your-key-here
LLM_MODEL=openai/gpt-oss-20b
```

Do not commit `.env`.

## Run

```powershell
python 02_threat_model.py
```

Enter a system name, paste a description, then press Enter on an empty line.

## Output

- `threat_model_<name>.json`: the full model, for use by later modules
- `threat_model_<name>.md`: a readable report with a risk register sorted by score

## How it works

```mermaid
flowchart TD
    A[User enters system name and description] --> B[Build prompt with OWASP 2026 IDs and ATLAS tactics]
    B --> C[LLM returns draft JSON]
    C --> D[Parse JSON]
    D --> E[Validate and repair against 01_models.py]
    E --> F[Score each threat: likelihood x impact]
    F --> G[Save JSON and Markdown report]
    D -- invalid JSON --> B
```

## Scoring

Score is likelihood (1 to 5) multiplied by impact (1 to 4), giving 1 to 20. A threat touching a high or critical sensitivity asset has its impact raised to high.

| Score | Level |
|---|---|
| 15 to 20 | critical |
| 10 to 14 | high |
| 5 to 9 | medium |
| 1 to 4 | low |

These cut-offs are this project's own convention, not an official NIST scale.

## Known limitations

- The output is an LLM draft. Review it before relying on it.
- OWASP LLM IDs only cover LLM risks, so conventional web threats can get a forced or wrong tag.
- Likelihood and impact labels come from the LLM, so scores tend to cluster.
- Rerun the script whenever the system changes. A threat model is a living document.