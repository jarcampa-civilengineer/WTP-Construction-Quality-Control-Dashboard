from datetime import datetime

STATUSES = {
    "Pending Review", "Accepted", "Rejected",
    "Deficient", "Corrective Action", "Closed"
}
SEVERITIES = {"Low", "Medium", "High"}

def require_fields(data, fields):
    missing = [name for name in fields if not str(data.get(name, "")).strip()]
    if missing:
        raise ValueError("Required fields missing: " + ", ".join(missing))

def validate_date(value, label="date"):
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except (TypeError, ValueError):
        raise ValueError(f"{label} must use YYYY-MM-DD format.")

def validate_status(value):
    if value not in STATUSES:
        raise ValueError("Status must be one of: " + ", ".join(sorted(STATUSES)))

def validate_severity(value):
    if value not in SEVERITIES:
        raise ValueError("Severity must be Low, Medium, or High.")
