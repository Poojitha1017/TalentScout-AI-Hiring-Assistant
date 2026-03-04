import re

def extract_company_name(text: str):
    """
    Very simple heuristic:
    Detect patterns like:
    - worked at TCS
    - working in Infosys
    - joined Google
    - at Microsoft
    """

    if not text:
        return None

    patterns = [
        r"at ([A-Z][A-Za-z0-9& ]+)",
        r"in ([A-Z][A-Za-z0-9& ]+)",
        r"worked at ([A-Z][A-Za-z0-9& ]+)",
        r"working at ([A-Z][A-Za-z0-9& ]+)",
        r"joined ([A-Z][A-Za-z0-9& ]+)"
    ]

    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return match.group(1).strip()

    return None