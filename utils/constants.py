"""
Application-wide constants for AML Vortex.
"""

# ==========================================================
# REQUIRED DATASET COLUMNS
# ==========================================================

REQUIRED_COLUMNS = [
    "transaction_id",
    "customer_id",
    "timestamp",
    "amount",
    "country",
    "transaction_type"
]

# ==========================================================
# AML PATTERNS
# ==========================================================

AML_PATTERNS = [
    "structuring",
    "smurfing",
    "layering",
    "rapid_cash_out",
    "high_velocity"
]

# ==========================================================
# RISK THRESHOLDS
# ==========================================================

LOW_RISK_THRESHOLD = 30
MEDIUM_RISK_THRESHOLD = 60
HIGH_RISK_THRESHOLD = 80

# ==========================================================
# RECOMMENDATIONS
# ==========================================================

MONITOR = "Monitor"
REVIEW = "Flag for Compliance Review"
REPORT = "Generate Suspicious Activity Report (SAR)"

# ==========================================================
# EXECUTION STATUS
# ==========================================================

SUCCESS = "SUCCESS"
FAILED = "FAILED"

# ==========================================================
# DEFAULT FILTERS
# ==========================================================

DEFAULT_TIME_WINDOW_DAYS = 30

# ==========================================================
# MODEL CONFIGURATION
# ==========================================================

ISOLATION_FOREST_CONTAMINATION = 0.02
RANDOM_STATE = 42