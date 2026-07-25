"""
Shared data contracts used across the AML Vortex project.

Every module communicates using these dataclasses.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional


# ==========================================================
# Planner Output
# ==========================================================

@dataclass
class ExecutionPlan:
    user_query: str
    intent: str
    aml_pattern: Optional[str]

    filters: Dict[str, Any] = field(default_factory=dict)

    need_loader: bool = True
    need_preprocessing: bool = True
    need_eda: bool = False
    need_feature_engineering: bool = True
    need_rule_engine: bool = False
    need_anomaly_detection: bool = False
    need_risk_scoring: bool = True
    need_explanation: bool = True
    need_recommendation: bool = True


# ==========================================================
# EDA Output
# ==========================================================

@dataclass
class EDAResult:
    summary: Dict[str, Any]
    missing_values: Dict[str, int]
    statistics: Dict[str, Any]
    charts: List[Any]


# ==========================================================
# Feature Engineering Output
# ==========================================================

@dataclass
class FeatureResult:
    feature_names: List[str]
    dataframe: Any


# ==========================================================
# Rule Engine Output
# ==========================================================

@dataclass
class RuleResult:
    customer_id: str
    transaction_id: str

    matched_rules: List[str]

    rule_score: float


# ==========================================================
# ML Output
# ==========================================================

@dataclass
class AnomalyResult:
    customer_id: str
    transaction_id: str

    anomaly_score: float

    is_anomaly: bool


# ==========================================================
# Risk Engine Output
# ==========================================================

@dataclass
class RiskResult:
    customer_id: str
    transaction_id: str

    risk_score: float

    risk_level: str


# ==========================================================
# Explanation Output
# ==========================================================

@dataclass
class ExplanationResult:
    customer_id: str
    transaction_id: str

    explanation: str


# ==========================================================
# Recommendation Output
# ==========================================================

@dataclass
class RecommendationResult:
    customer_id: str
    transaction_id: str

    action: str


# ==========================================================
# Final Agent Response
# ==========================================================

@dataclass
class AgentResponse:

    execution_plan: ExecutionPlan

    eda_result: Optional[EDAResult] = None

    feature_result: Optional[FeatureResult] = None

    rule_result: Optional[List[RuleResult]] = None

    anomaly_result: Optional[List[AnomalyResult]] = None

    risk_result: Optional[List[RiskResult]] = None

    explanations: Optional[List[ExplanationResult]] = None

    recommendations: Optional[List[RecommendationResult]] = None

    execution_time: float = 0.0