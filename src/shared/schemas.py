from pydantic import BaseModel, Field
from datetime import datetime
from typing import Dict, Any, List, Optional
from enum import Enum
import uuid

class LogType(str, Enum):
    FIREWALL = "firewall"
    AUTH = "auth"
    EDR = "edr"
    SYSTEM = "system"

class NormalizedLog(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime
    log_type: LogType
    src_ip: Optional[str] = None
    dst_ip: Optional[str] = None
    user: Optional[str] = None
    action: str
    raw_data: Dict[str, Any] = {}

class FeatureVector(BaseModel):
    entity_id: str  # IP or User
    timestamp: datetime
    features: Dict[str, float]  # e.g., {"failed_logins_1h": 5.0}

class Alert(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime
    score: float  # 0-100 anomaly score
    description: str
    related_logs: List[str]  # IDs of logs related to this alert

class IncidentSeverity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class Incident(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = Field(default_factory=datetime.now)
    severity: IncidentSeverity
    alerts: List[Alert]
    summary: str
    remediation_steps: List[str] = []
    status: str = "open"
