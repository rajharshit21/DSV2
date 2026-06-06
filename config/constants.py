"""
config/constants.py

DataSentinel AI

Global constants used across the system.

Rules:
------
- No business logic
- No file operations
- No environment variables
- Constants only
"""

# =====================================================
# APP
# =====================================================

APP_NAME = "DataSentinel AI"

APP_VERSION = "2.0.0"

DEFAULT_DATASET_TYPE = "general"


# =====================================================
# RISK THRESHOLDS
# =====================================================

RISK_LOW = 0.25

RISK_MEDIUM = 0.50

RISK_HIGH = 0.75


# =====================================================
# TRUST THRESHOLDS
# =====================================================

TRUST_POOR = 40

TRUST_FAIR = 60

TRUST_GOOD = 80

TRUST_EXCELLENT = 90


# =====================================================
# QUALITY LABELS
# =====================================================

LABEL_CLEAN = "Clean"

LABEL_NOISY = "Noisy"

LABEL_SUSPICIOUS = "Suspicious"

LABEL_HIGH_RISK = "High-Risk"


# =====================================================
# DATA TYPES
# =====================================================

NUMERIC_TYPES = [
    "integer",
    "float"
]

CATEGORICAL_TYPES = [
    "string",
    "category"
]

DATETIME_TYPES = [
    "datetime"
]


# =====================================================
# FILE TYPES
# =====================================================

SUPPORTED_FILE_TYPES = [
    ".csv",
    ".xlsx"
]


# =====================================================
# DATASET CLASSIFICATIONS
# =====================================================

DATASET_TYPES = [
    "sales",
    "finance",
    "supply_chain",
    "marketing",
    "customer",
    "inventory",
    "healthcare",
    "general"
]


# =====================================================
# CHART TYPES
# =====================================================

CHART_LINE = "line"

CHART_BAR = "bar"

CHART_SCATTER = "scatter"

CHART_HISTOGRAM = "histogram"

CHART_BOXPLOT = "boxplot"

CHART_HEATMAP = "heatmap"

CHART_MISSINGNESS = "missingness"


# =====================================================
# ML SETTINGS
# =====================================================

MIN_TRAINING_SAMPLES = 25

MIN_CLASS_COUNT = 2


# =====================================================
# REPORT TYPES
# =====================================================

REPORT_JSON = "json"

REPORT_HTML = "html"

REPORT_PDF = "pdf"


# =====================================================
# DIRECTORY NAMES
# =====================================================

REPORTS_DIR = "reports"

DATA_DIR = "data"

MODELS_DIR = "models"

MEMORY_DIR = "memory"


# =====================================================
# OPENAI
# =====================================================

DEFAULT_OPENAI_MODEL = "gpt-5.5"