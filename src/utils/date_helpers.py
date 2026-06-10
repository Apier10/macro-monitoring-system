from datetime import datetime

def normalize_date(date_str):
    """Convert various date formats to YYYY-MM-DD."""
    return datetime.strptime(date_str, "%Y-%m-%d").date()

def current_timestamp():
    """Return current UTC timestamp."""
    return datetime.utcnow().isoformat()
