# rules.py
import re

def analyze_log(redacted_text: str):
    """
    Very basic rule-based checks for common errors in logs.
    Returns a dict summarizing issues.
    """
    issues = []

    # Example: look for ERROR or WARN lines
    error_lines = [line for line in redacted_text.splitlines() if "ERROR" in line]
    warn_lines = [line for line in redacted_text.splitlines() if "WARN" in line]

    if error_lines:
        issues.append({"type": "errors", "count": len(error_lines), "examples": error_lines[:5]})
    if warn_lines:
        issues.append({"type": "warnings", "count": len(warn_lines), "examples": warn_lines[:5]})

    # Example: detect connection issues
    if re.search(r'connection (failed|refused|timed out)', redacted_text, re.IGNORECASE):
        issues.append({"type": "connection_issue", "message": "Detected connection failures."})

    # Example: detect authentication failures
    if "Authentication failed" in redacted_text or "Bad credentials" in redacted_text:
        issues.append({"type": "authentication_issue", "message": "Detected authentication failures."})

    # Example: detect database problems
    if "database connection failed" in redacted_text.lower():
        issues.append({"type": "database_issue", "message": "Database errors detected."})

    return {"summary": f"{len(error_lines)} errors, {len(warn_lines)} warnings", "issues": issues}
