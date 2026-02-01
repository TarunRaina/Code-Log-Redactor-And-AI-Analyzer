# redact.py
import re

# Regex patterns for sensitive info
PATTERNS = {
    "email": re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'),
    "ssn": re.compile(r'\b\d{3}-\d{2}-\d{4}\b'),
    "credit_card": re.compile(r'\b(?:\d[ -]*?){13,16}\b'),
    "transaction_id": re.compile(r'\bTXN_[A-Za-z0-9_]+\b'),
    "order_id": re.compile(r'\bORD_[A-Za-z0-9_]+\b'),
    "api_key": re.compile(r'\bapi_key_[A-Za-z0-9]+\b'),
    "oauth_token": re.compile(r'\b(?:auth_code|ref_tok|token)_[A-Za-z0-9._]+\b'),
    "ip_address": re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b'),
    "password": re.compile(r'"password":\s*".+?"'),
    "username": re.compile(r'"username":\s*".+?"'),
    "filename": re.compile(r'\b[\w-]+\.pdf\b'),
    "hostnames": re.compile(r'\b(?:[a-z0-9]+[-.])+[a-z]{2,}\b', re.IGNORECASE),
    "full_names": re.compile(r'\b([A-Z][a-z]+(?:\s[A-Z][a-z]+)+)\b'),
    "phone_number": re.compile(r'\+?\d{1,3}[-.\s]?\(?\d{1,4}\)?[-.\s]?\d{1,4}[-.\s]?\d{1,9}\b')
}

def redact_text(text: str) -> str:
    """
    Redacts all sensitive information in the text.
    """
    for key, pattern in PATTERNS.items():
        text = pattern.sub(f"[REDACTED_{key.upper()}]", text)
    return text

def redact_file(input_file: str, output_file: str):
    """
    Reads a file, redacts sensitive info, writes to output file.
    """
    with open(input_file, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    redacted_content = redact_text(content)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(redacted_content)

    print(f"Redaction complete. Output saved to {output_file}")
