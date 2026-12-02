# 02_threat_model.py
# Threat-modeling engine for AI systems.
#
# This file implements the workflow described in the Module 01 README:
#   NIST AI RMF  -> the process (Govern, Map, Measure, Manage)
#   MITRE ATLAS  -> how an attacker would reach the asset (attack paths)
#   OWASP LLM    -> the named risk each path lands on (2026 edition IDs)
#
# The flow is:
#   1. Ask the user for a system name and description.
#   2. Ask an LLM to propose assets, threats, attack paths and mitigations
#      as structured JSON.
#   3. Validate and normalize that JSON into the pydantic models defined
#      in 01_models.py. Anything the LLM got slightly wrong (for example an
#      asset name that does not exist) is repaired instead of crashing.
#   4. Score every threat with a deterministic formula (not the LLM).
#   5. Save the result as JSON and as a Markdown report.
#
# Requirements: pydantic, groq, python-dotenv (optional).
# Set GROQ_API_KEY (and optionally LLM_MODEL) in your environment or in a .env file.

import difflib
import importlib.util
import json
import os
import re
import sys
from pathlib import Path
from typing import Any
from uuid import UUID

# The models file starts with a digit ("01_models.py"), so a normal
# "import 01_models" is a syntax error. We load it by file path instead.
HERE = Path(__file__).resolve().parent


def _load_models_module() -> Any:
    spec = importlib.util.spec_from_file_location("models_01", HERE / "01_models.py")
    if spec is None or spec.loader is None:
        raise ImportError("Could not locate 01_models.py next to this file.")
    module = importlib.util.module_from_spec(spec)
    sys.modules["models_01"] = module
    spec.loader.exec_module(module)
    return module


models = _load_models_module()

Asset = models.Asset
AssetType = models.AssetType
AttackPath = models.AttackPath
Likelihood = models.Likelihood
Mitigation = models.Mitigation
NISTFunction = models.NISTFunction
RiskAssessment = models.RiskAssessment
RiskStatus = models.RiskStatus
Severity = models.Severity
Threat = models.Threat
ThreatModel = models.ThreatModel

# Optional: load ANTHROPIC_API_KEY from a .env file if python-dotenv exists.
try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

# The model name is read from LLM_MODEL in the .env file, with a default.
LLM_MODEL = os.getenv("LLM_MODEL", "openai/gpt-oss-20b")


# Reference data from the README. Giving the LLM the exact list of allowed
# values keeps its answers consistent and lets us validate them afterwards.

# OWASP Top 10 for LLM Applications, 2026 edition. The year is always kept
# next to the ID because the 2025 and 2026 numbering differ.
OWASP_2026 = {
    "LLM01:2026": "Prompt Injection",
    "LLM02:2026": "Sensitive Information Disclosure",
    "LLM03:2026": "Excessive Agency",
    "LLM04:2026": "Supply Chain",
    "LLM05:2026": "Data and Model Poisoning",
    "LLM06:2026": "Unbounded Consumption",
    "LLM07:2026": "Misinformation",
    "LLM08:2026": "Hidden Context Exposure",
    "LLM09:2026": "Vector and Embedding Weaknesses",
    "LLM10:2026": "Improper Output Handling",
}

# MITRE ATLAS tactic names used in the README attack-path example.
# ATLAS has more tactics than this; see atlas.mitre.org for the full matrix.
ATLAS_TACTICS = [
    "Reconnaissance",
    "Resource Development",
    "Initial Access",
    "Execution",
    "Persistence",
    "Defense Evasion",
    "Tool Abuse",
    "Collection",
    "Exfiltration",
    "Impact",
]

# Likelihood (1-5) multiplied by impact (1-4) gives a score from 1 to 20,
# which matches the range allowed by RiskAssessment.risk_score.
LIKELIHOOD_VALUE = {
    Likelihood.RARE: 1,
    Likelihood.UNLIKELY: 2,
    Likelihood.POSSIBLE: 3,
    Likelihood.LIKELY: 4,
    Likelihood.ALMOST_CERTAIN: 5,
}
IMPACT_VALUE = {
    Severity.LOW: 1,
    Severity.MEDIUM: 2,
    Severity.HIGH: 3,
    Severity.CRITICAL: 4,
}


# Step 1: collect input from the user.

def read_multiline(prompt: str) -> str:
    """Read a description that may span several lines.

    A plain input() call only reads one line, so pasting a multi-line
    paragraph makes the remaining lines spill into the terminal as commands.
    Here we keep reading until the user enters an empty line. The user can
    also type the path of a .txt or .md file and its content is loaded.
    """
    print(prompt)
    print("(Paste your text, then press Enter on an empty line to finish.)")
    lines: list[str] = []
    while True:
        try:
            line = input("> " if not lines else "  ")
        except EOFError:
            break
        if line.strip() == "":
            if lines:
                break
            continue
        lines.append(line.strip())

    text = " ".join(lines)

    # If the whole input looks like an existing file path, load that file.
    candidate = Path(text.strip('"'))
    if len(lines) == 1 and candidate.suffix in {".txt", ".md"} and candidate.is_file():
        text = candidate.read_text(encoding="utf-8").strip()
    return text


# Step 2: ask the LLM for a draft threat model.

def build_prompt(system_name: str, system_description: str) -> str:
    """Create the instruction sent to the LLM.

    The model is told to answer with JSON only and to use a closed set of
    enum values, so that the validation step later has little to repair.
    """
    owasp_list = "\n".join(f"- {k}: {v}" for k, v in OWASP_2026.items())
    return f"""You are a security engineer performing a threat model of an AI-enabled system.
Use three public frameworks together:
- NIST AI RMF functions (govern, map, measure, manage) to say which activity addresses the threat.
- MITRE ATLAS tactics to describe the attacker's path in ordered steps.
- OWASP Top 10 for LLM Applications (2026 edition) to name the risk category.

System name: {system_name}
System description: {system_description}

Return ONLY one JSON object, no prose and no code fences, with this shape:
{{
  "assets": [
    {{"name": str, "asset_type": one of {[t.value for t in AssetType]},
      "description": str, "sensitivity": one of {[s.value for s in Severity]}}}
  ],
  "threats": [
    {{"title": str, "description": str,
      "affected_assets": [asset names copied EXACTLY from the assets list above],
      "owasp_category": one of the IDs below,
      "atlas_technique": one tactic from {ATLAS_TACTICS},
      "nist_function": one of {[n.value for n in NISTFunction]},
      "likelihood": one of {[l.value for l in Likelihood]},
      "impact": one of {[s.value for s in Severity]},
      "attack_path_steps": [3 to 6 short strings, in order, describing the documented path conceptually],
      "mitigations": [{{"title": str, "description": str}}]}}
  ]
}}

OWASP 2026 IDs:
{owasp_list}

Rules:
- Define 5 to 9 assets first, then reference only those names in affected_assets.
- Produce 8 to 12 threats covering both classic web risks (authentication, session
  handling, API abuse, database exposure, payments, third-party services) and
  AI-specific risks (prompt injection, sensitive information disclosure,
  excessive agency, improper output handling, unbounded consumption).
- Mitigations must be concrete engineering controls, for example enforcing access
  control before data enters the context window, least-privilege tools, human
  approval for irreversible actions, output encoding, rate limits.
- Attack path steps are high-level analysis notes. Do not include exploit code or payloads.
"""


def call_llm(prompt: str) -> str:
    """Send the prompt to the LLM and return the raw text answer."""
    try:
        from groq import Groq
    except ImportError as exc:
        raise RuntimeError("The 'groq' package is not installed. Run: uv add groq") from exc

    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError("GROQ_API_KEY is not set.")

    client = Groq()
    request: dict[str, Any] = {
        "model": LLM_MODEL,
        "messages": [{"role": "user", "content": prompt}],
        # Reasoning models spend part of this budget on hidden thinking,
        # so it is set higher than the JSON alone would need.
        "max_completion_tokens": 12000,
        "temperature": 0.3,
    }

    # JSON mode asks the API to return valid JSON. Not every model supports
    # it, so if the first call is rejected we retry once without it.
    try:
        response = client.chat.completions.create(
            response_format={"type": "json_object"}, **request
        )
    except Exception:
        response = client.chat.completions.create(**request)

    return response.choices[0].message.content or ""


def parse_json(raw: str) -> dict[str, Any]:
    """Extract a JSON object from the LLM answer.

    Models sometimes wrap JSON in code fences or add a sentence before it,
    so we cut from the first "{" to the last "}" before parsing.
    """
    start = raw.find("{")
    end = raw.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError("The LLM answer did not contain a JSON object.")
    return json.loads(raw[start : end + 1])


# Step 3: validate and repair the draft.

def to_enum(enum_cls: Any, value: Any, default: Any) -> Any:
    """Convert a loose string into an enum member, falling back to a default.

    This protects the pipeline from values such as "High" or "very likely"
    that are close to valid but not exact.
    """
    if isinstance(value, enum_cls):
        return value
    text = str(value or "").strip().lower().replace(" ", "_").replace("-", "_")
    for member in enum_cls:
        if member.value == text:
            return member
    return default


def normalize_name(name: str) -> str:
    """Lowercase and strip punctuation so near-identical names compare equal."""
    return re.sub(r"[^a-z0-9]+", " ", name.lower()).strip()


def guess_asset_type(name: str) -> AssetType:
    """Pick a reasonable AssetType for an asset the LLM mentioned but never defined."""
    n = name.lower()
    if any(w in n for w in ("llm", "model", "ai ")):
        return AssetType.LLM
    if any(w in n for w in ("vector", "embedding")):
        return AssetType.VECTOR_DATABASE
    if "api" in n:
        return AssetType.API
    if "tool" in n:
        return AssetType.TOOL
    if any(w in n for w in ("dataset", "training")):
        return AssetType.DATASET
    if any(w in n for w in ("user", "guest", "customer", "rsvp", "personal")):
        return AssetType.USER_DATA
    return AssetType.SYSTEM_DATA


class AssetRegistry:
    """Keeps every asset and resolves names to asset IDs.

    The original crash happened because a threat referred to an asset called
    'User Data Store' that was never defined. LLMs are not consistent about
    naming, so the registry resolves a name in three steps:
      1. exact match after normalization,
      2. fuzzy match against known names,
      3. otherwise create a new asset so the threat is never silently dropped.
    """

    def __init__(self) -> None:
        self.assets: list[Asset] = []
        self._by_name: dict[str, Asset] = {}
        self.auto_created: list[str] = []

    def add(self, asset: Asset) -> None:
        key = normalize_name(asset.name)
        if key in self._by_name:
            return
        self.assets.append(asset)
        self._by_name[key] = asset

    def resolve(self, name: str) -> UUID:
        key = normalize_name(name)
        if key in self._by_name:
            return self._by_name[key].id

        close = difflib.get_close_matches(key, list(self._by_name), n=1, cutoff=0.6)
        if close:
            return self._by_name[close[0]].id

        # Substring match handles "User Data Store" vs "User Data".
        for known_key, asset in self._by_name.items():
            if key in known_key or known_key in key:
                return asset.id

        created = Asset(
            name=name.strip()[:200] or "Unnamed asset",
            asset_type=guess_asset_type(name),
            description="Added automatically because a threat referenced it but "
            "the draft did not define it. Review this asset.",
            sensitivity=Severity.MEDIUM,
        )
        self.add(created)
        self.auto_created.append(created.name)
        return created.id


def normalize_owasp(value: Any) -> str | None:
    """Return a valid 'LLMxx:2026' ID, or None if the value is unusable."""
    match = re.search(r"LLM\s*0?(\d{1,2})", str(value or ""), re.IGNORECASE)
    if not match:
        return None
    key = f"LLM{int(match.group(1)):02d}:2026"
    return key if key in OWASP_2026 else None


def normalize_atlas(value: Any) -> str | None:
    """Match the technique to a known tactic name, ignoring case."""
    text = str(value or "").strip().lower()
    for tactic in ATLAS_TACTICS:
        if tactic.lower() == text or tactic.lower() in text:
            return tactic
    return str(value).strip()[:200] if value else None


def build_threat_model(
    system_name: str, system_description: str, draft: dict[str, Any]
) -> tuple[ThreatModel, list[str]]:
    """Turn the raw JSON draft into validated pydantic objects.

    Returns the ThreatModel and a list of warnings describing anything that
    had to be repaired, so the user can see what was changed.
    """
    warnings: list[str] = []
    registry = AssetRegistry()

    for raw in draft.get("assets", []):
        try:
            registry.add(
                Asset(
                    name=str(raw["name"])[:200],
                    asset_type=to_enum(AssetType, raw.get("asset_type"), AssetType.SYSTEM_DATA),
                    description=str(raw.get("description") or raw["name"])[:2000],
                    sensitivity=to_enum(Severity, raw.get("sensitivity"), Severity.MEDIUM),
                )
            )
        except (KeyError, ValueError) as exc:
            warnings.append(f"Skipped an invalid asset: {exc}")

    threats: list[Threat] = []
    attack_paths: list[AttackPath] = []
    assessments: list[RiskAssessment] = []
    mitigations: list[Mitigation] = []

    for raw in draft.get("threats", []):
        title = str(raw.get("title") or "").strip()
        if not title:
            warnings.append("Skipped a threat with no title.")
            continue

        asset_ids = [registry.resolve(str(n)) for n in raw.get("affected_assets", [])]
        # Remove duplicates while keeping order.
        asset_ids = list(dict.fromkeys(asset_ids))

        owasp = normalize_owasp(raw.get("owasp_category"))
        if owasp is None:
            warnings.append(f"Threat '{title}' had no valid OWASP 2026 category.")

        threat = Threat(
            title=title[:200],
            description=str(raw.get("description") or title)[:4000],
            affected_asset_ids=asset_ids,
            owasp_category=owasp,
            atlas_technique=normalize_atlas(raw.get("atlas_technique")),
            nist_function=to_enum(NISTFunction, raw.get("nist_function"), NISTFunction.MAP),
            likelihood=to_enum(Likelihood, raw.get("likelihood"), Likelihood.POSSIBLE),
            impact=to_enum(Severity, raw.get("impact"), Severity.MEDIUM),
        )
        threats.append(threat)

        steps = [str(s) for s in raw.get("attack_path_steps", []) if str(s).strip()]
        if steps:
            attack_paths.append(
                AttackPath(
                    threat_id=threat.id,
                    title=f"Attack path: {threat.title}"[:200],
                    description=threat.description,
                    steps=steps,
                    affected_asset_ids=asset_ids,
                )
            )

        for m in raw.get("mitigations", []):
            if isinstance(m, dict) and m.get("title"):
                mitigations.append(
                    Mitigation(
                        threat_id=threat.id,
                        title=str(m["title"])[:200],
                        description=str(m.get("description") or m["title"])[:4000],
                    )
                )

        assessments.append(assess_threat(threat, len(asset_ids), registry))

    for name in registry.auto_created:
        warnings.append(f"Asset '{name}' was referenced but not defined, so it was created.")

    model = ThreatModel(
        system_name=system_name[:200],
        system_description=system_description[:4000],
        assets=registry.assets,
        threats=threats,
        attack_paths=attack_paths,
        risk_assessments=assessments,
        mitigations=mitigations,
    )
    return model, warnings


# Step 4: deterministic risk scoring.

def level_from_score(score: int) -> Severity:
    """Map a 1-20 score onto a risk level. These cut-offs are our own
    convention for this project, not an official NIST scale."""
    if score >= 15:
        return Severity.CRITICAL
    if score >= 10:
        return Severity.HIGH
    if score >= 5:
        return Severity.MEDIUM
    return Severity.LOW


def assess_threat(threat: Threat, asset_count: int, registry: AssetRegistry) -> RiskAssessment:
    """Score one threat as likelihood x impact.

    The LLM proposes the likelihood and impact labels, but the arithmetic is
    done here so the same input always gives the same score. Threats that
    touch a high-sensitivity asset get a documented adjustment to impact.
    """
    impact = threat.impact
    sensitive_assets = [
        a for a in registry.assets
        if a.id in threat.affected_asset_ids
        and a.sensitivity in (Severity.HIGH, Severity.CRITICAL)
    ]
    bumped = False
    if sensitive_assets and impact in (Severity.LOW, Severity.MEDIUM):
        impact = Severity.HIGH
        bumped = True

    score = LIKELIHOOD_VALUE[threat.likelihood] * IMPACT_VALUE[impact]
    rationale = (
        f"likelihood {threat.likelihood.value} ({LIKELIHOOD_VALUE[threat.likelihood]}) x "
        f"impact {impact.value} ({IMPACT_VALUE[impact]}) = {score}."
    )
    if bumped:
        names = ", ".join(a.name for a in sensitive_assets)
        rationale += f" Impact raised to high because it touches sensitive asset(s): {names}."

    return RiskAssessment(
        threat_id=threat.id,
        likelihood=threat.likelihood,
        impact=impact,
        risk_score=score,
        risk_level=level_from_score(score),
        rationale=rationale,
    )


# Step 5: output.

def render_markdown(tm: ThreatModel, warnings: list[str]) -> str:
    """Build a readable report, with threats sorted from highest to lowest risk."""
    asset_names = {a.id: a.name for a in tm.assets}
    assessments = {r.threat_id: r for r in tm.risk_assessments}
    paths = {p.threat_id: p for p in tm.attack_paths}

    out: list[str] = [f"# Threat Model: {tm.system_name}", "", tm.system_description, ""]

    out += ["## Assets", "", "| Asset | Type | Sensitivity |", "|---|---|---|"]
    for a in tm.assets:
        out.append(f"| {a.name} | {a.asset_type.value} | {a.sensitivity.value} |")

    ranked = sorted(
        tm.threats,
        key=lambda t: assessments[t.id].risk_score or 0,
        reverse=True,
    )

    out += ["", "## Risk Register", "", "| Score | Level | Threat | OWASP | ATLAS | NIST |", "|---|---|---|---|---|---|"]
    for t in ranked:
        r = assessments[t.id]
        owasp = f"{t.owasp_category} {OWASP_2026.get(t.owasp_category or '', '')}".strip()
        nist = t.nist_function.value if t.nist_function else ""
        out.append(
            f"| {r.risk_score} | {r.risk_level.value if r.risk_level else ''} | "
            f"{t.title} | {owasp} | {t.atlas_technique or ''} | {nist} |"
        )

    out += ["", "## Threat Details", ""]
    for t in ranked:
        r = assessments[t.id]
        out += [f"### {t.title}", "", t.description, ""]
        out.append("Affected assets: " + ", ".join(asset_names[i] for i in t.affected_asset_ids))
        out.append(f"Score: {r.rationale}")
        if t.id in paths:
            out += ["", "Attack path:"]
            out += [f"{n}. {s}" for n, s in enumerate(paths[t.id].steps, start=1)]
        mits = [m for m in tm.mitigations if m.threat_id == t.id]
        if mits:
            out += ["", "Mitigations:"]
            out += [f"- {m.title}: {m.description}" for m in mits]
        out.append("")

    if warnings:
        out += ["## Notes From Validation", ""]
        out += [f"- {w}" for w in warnings]

    return "\n".join(out)


def save_outputs(tm: ThreatModel, warnings: list[str]) -> tuple[Path, Path]:
    """Write the JSON model and the Markdown report next to this script."""
    slug = re.sub(r"[^a-z0-9]+", "_", tm.system_name.lower()).strip("_")[:40] or "system"
    json_path = HERE / f"threat_model_{slug}.json"
    md_path = HERE / f"threat_model_{slug}.md"
    json_path.write_text(tm.model_dump_json(indent=2), encoding="utf-8")
    md_path.write_text(render_markdown(tm, warnings), encoding="utf-8")
    return json_path, md_path


def generate_threat_model(
    system_name: str, system_description: str, retries: int = 2
) -> tuple[ThreatModel, list[str]]:
    """Run the full pipeline, retrying if the LLM returns unusable JSON."""
    prompt = build_prompt(system_name, system_description)
    last_error: Exception | None = None
    for attempt in range(retries + 1):
        try:
            draft = parse_json(call_llm(prompt))
            return build_threat_model(system_name, system_description, draft)
        except (ValueError, json.JSONDecodeError) as exc:
            last_error = exc
            print(f"Attempt {attempt + 1} failed ({exc}). Retrying...")
    raise RuntimeError(f"Could not produce a valid threat model: {last_error}")


def main() -> None:
    system_name = input("Enter the system name: ").strip()
    if not system_name:
        print("A system name is required.")
        return

    system_description = read_multiline("Describe the system you want to threat-model.")
    if not system_description:
        print("A system description is required.")
        return

    try:
        tm, warnings = generate_threat_model(system_name, system_description)
    except RuntimeError as exc:
        print(f"Threat-model generation failed: {exc}")
        return

    json_path, md_path = save_outputs(tm, warnings)

    print(f"\nAssets: {len(tm.assets)}  Threats: {len(tm.threats)}  "
          f"Attack paths: {len(tm.attack_paths)}  Mitigations: {len(tm.mitigations)}")
    top = sorted(tm.risk_assessments, key=lambda r: r.risk_score or 0, reverse=True)[:3]
    titles = {t.id: t.title for t in tm.threats}
    print("Top risks:")
    for r in top:
        print(f"  {r.risk_score:>2} {r.risk_level.value:<8} {titles[r.threat_id]}")
    for w in warnings:
        print(f"Note: {w}")
    print(f"\nSaved: {json_path.name}\nSaved: {md_path.name}")


if __name__ == "__main__":
    main()