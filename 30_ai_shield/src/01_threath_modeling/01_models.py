# 01_models.py
# Defines the data structures used throughout the AI threat-modeling engine.
# This file is responsible for data structure and validation, not risk calculation.

from datetime import datetime, timezone
from enum import Enum
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

# Enums restrict fields to predefined values.
# Inheriting from str and Enum makes their values string-compatible,
# which is useful when working with APIs, JSON, and Pydantic.

class AssetType(str, Enum):
    LLM = "llm"
    DATASET = "dataset"
    VECTOR_DATABASE = "vector_database"
    API = "api"
    TOOL = "tool"
    USER_DATA = "user_data"
    SYSTEM_DATA = "system_data"

class Severity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class Likelihood(str, Enum):
    RARE = "rare"
    UNLIKELY = "unlikely"
    POSSIBLE = "possible"
    LIKELY = "likely"
    ALMOST_CERTAIN = "almost_certain"

class RiskStatus(str, Enum):
    IDENTIFIED = "identified"
    MITIGATED = "mitigated"
    ACCEPTED = "accepted"
    MONITORED = "monitored"

class NISTFunction(str, Enum):
    GOVERN = "govern"
    MAP = "map"
    MEASURE = "measure"
    MANAGE = "manage"

class MitigationStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    IMPLEMENTED = "implemented"
    VERIFIED = "verified"

# An Asset represents something within the AI system that we need to protect.
# Examples: an LLM, database, API, dataset, or user information.

class Asset(BaseModel):
    # UUID = Universally Unique Identifier.
    # uuid4 generates a new unique ID when a new Asset is created.
    id: UUID = Field(default_factory=uuid4)

    # Required fields: no default means the caller must provide these values.
    name: str = Field(min_length=1, max_length=200)
    asset_type: AssetType
    description: str = Field(min_length=1, max_length=2000)

    # Defaults to MEDIUM if the caller doesn't provide sensitivity.
    sensitivity: Severity = Severity.MEDIUM

# A Threat represents a potential security problem affecting one or more assets.

class Threat(BaseModel):
    id: UUID = Field(default_factory=uuid4)

    title: str = Field(min_length=1, max_length=200)
    description: str = Field(min_length=1, max_length=4000)

    # Stores IDs of assets affected by this threat.
    # A fresh empty list is created for each Threat instance.
    affected_asset_ids: list[UUID] = Field(default_factory=list)

    # Framework classifications are optional because a threat may not
    # have been mapped to a framework yet.
    owasp_category: str | None = None
    atlas_technique: str | None = None
    nist_function: NISTFunction | None = None

    # These describe the probability and potential consequence
    # of the threat. The engine will evaluate these later.
    likelihood: Likelihood = Likelihood.POSSIBLE
    impact: Severity = Severity.MEDIUM

    # The current state of this threat in the risk-management process.
    status: RiskStatus = RiskStatus.IDENTIFIED

# An AttackPath represents a conceptual path through which a threat
# could affect a system. It records the path for analysis and reporting.
# It does not execute attacks.

class AttackPath(BaseModel):
    id: UUID = Field(default_factory=uuid4)

    # Connects this attack path to the threat it describes.
    threat_id: UUID

    title: str = Field(min_length=1, max_length=200)
    description: str = Field(min_length=1, max_length=4000)

    # Ordered descriptions of the path's stages.
    # These are documented analysis steps, not executable instructions.
    steps: list[str] = Field(default_factory=list)

    # Assets involved in this documented path.
    affected_asset_ids: list[UUID] = Field(default_factory=list)

# A RiskAssessment stores the result of evaluating a particular threat.
# Risk-scoring logic will be implemented in threat_model.py.
# This model stores the resulting assessment data.

class RiskAssessment(BaseModel):
    id: UUID = Field(default_factory=uuid4)

    # Connects this assessment to the Threat it evaluates.
    threat_id: UUID

    likelihood: Likelihood
    impact: Severity

    # Optional score: the engine can populate it after calculating risk.
    # We use 1-20 here as an example scoring range for our future engine.
    # This is NOT an official NIST scoring scale.
    risk_score: int | None = Field(default=None, ge=1, le=20)

    # A recorded classification of the overall risk.
    risk_level: Severity | None = None

    # Why this assessment was made.
    rationale: str | None = Field(default=None, max_length=4000)

    # Current assessment lifecycle status.
    status: RiskStatus = RiskStatus.IDENTIFIED

# A Mitigation represents a security control or corrective action
# intended to reduce or address a particular threat.

class Mitigation(BaseModel):
    id: UUID = Field(default_factory=uuid4)

    # Links this mitigation to a specific Threat.
    threat_id: UUID

    title: str = Field(min_length=1, max_length=200)
    description: str = Field(min_length=1, max_length=4000)

    # Tracks implementation progress.
    implementation_status: MitigationStatus = MitigationStatus.PENDING

# ThreatModel is the root/parent model of an entire threat assessment.
# It groups all assessment data belonging to one AI system.

class ThreatModel(BaseModel):
    id: UUID = Field(default_factory=uuid4)

    # Identifies the system being assessed.
    system_name: str = Field(min_length=1, max_length=200)
    system_description: str = Field(min_length=1, max_length=4000)

    # Each collection holds instances of its respective model.
    # default_factory=list ensures each ThreatModel gets its own lists.
    assets: list[Asset] = Field(default_factory=list)
    threats: list[Threat] = Field(default_factory=list)
    attack_paths: list[AttackPath] = Field(default_factory=list)
    risk_assessments: list[RiskAssessment] = Field(default_factory=list)
    mitigations: list[Mitigation] = Field(default_factory=list)

    # Automatically records the creation time in timezone-aware UTC.
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )