import re
from datetime import datetime
from config import EXIT_KEYWORDS


# =====================================================
# Exit Detection
# =====================================================

def is_exit(text):
    if not text:
        return False

    text = text.lower().strip()
    return any(keyword in text for keyword in EXIT_KEYWORDS)


# =====================================================
# Email Validation
# =====================================================

def valid_email(email):
    if not email:
        return False

    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    return re.match(pattern, email.strip()) is not None


# =====================================================
# Full Name Extraction
# =====================================================

def extract_full_name(user_input: str):
    if not user_input:
        return None

    cleaned = re.sub(
        r"(good morning|good evening|good afternoon|hi|hello|hey|i am|i'm|my name is|this is)",
        "",
        user_input,
        flags=re.IGNORECASE,
    ).strip()

    cleaned = re.sub(r"[^\w\s]", "", cleaned)

    parts = cleaned.split()

    if len(parts) >= 2:
        return f"{parts[0].capitalize()} {parts[-1].capitalize()}"

    return None


# =====================================================
# Strict Name Validation
# =====================================================

def valid_name(name: str) -> bool:
    if not name:
        return False

    name = name.strip()

    if not re.fullmatch(r"[A-Za-z ]+", name):
        return False

    parts = name.split()
    if len(parts) < 2:
        return False

    if len(parts[0]) < 2:
        return False

    dangerous_keywords = {"drop", "delete", "insert", "update", "select"}
    if any(word in name.lower() for word in dangerous_keywords):
        return False

    return True


# =====================================================
# Experience Parsing
# =====================================================

def parse_experience(text):
    if not text:
        return None

    text = text.lower()

    if "-" in text:
        return None

    fresher_keywords = [
        "fresher",
        "no experience",
        "recent graduate",
        "0 year",
        "0 years"
    ]

    if any(keyword in text for keyword in fresher_keywords):
        return 0

    match = re.search(r"\d+(\.\d+)?\s*(year|years)", text)

    if match:
        value = float(match.group(0).split()[0])
        if value >= 0:
            return int(value)

    return None


# =====================================================
# Smart Tech Stack Cleaner
# =====================================================

def clean_tech_stack(text: str):
    if not text:
        return []

    raw_items = [item.strip() for item in text.split(",")]
    cleaned = []

    for item in raw_items:
        item_clean = re.sub(r"[^A-Za-z0-9+#.\- ]", "", item).strip()

        if not item_clean:
            continue

        lower_item = item_clean.lower()

        if lower_item in {"null", "none", "na", "n/a", "nil"}:
            continue

        if re.fullmatch(r"\d+", item_clean):
            continue

        if not re.search(r"[A-Za-z]", item_clean):
            continue

        if len(item_clean) < 2:
            continue

        cleaned.append(item_clean)

    return list(dict.fromkeys(cleaned))


# =====================================================
# Answer Quality Validation
# =====================================================

def is_meaningful_answer(text: str, tech_stack=None):
    if not text or len(text.strip()) < 8:
        return False

    words = text.strip().split()
    if len(words) < 5:
        return False

    if tech_stack:
        lowered = text.lower()
        if not any(skill.lower() in lowered for skill in tech_stack):
            return False

    return True


# =====================================================
# STRONG Timeline Conflict Detection (FIXED)
# =====================================================

def has_timeline_conflict(text: str) -> bool:
    if not text:
        return False

    text_lower = text.lower()
    exp = parse_experience(text)

    if exp is None:
        return False

    # Detect student patterns flexibly
    student_pattern = r"(currently\s+.*year|currently\s+studying|pursuing|undergraduate|college)"
    is_current_student = re.search(student_pattern, text_lower) is not None

    # Detect graduation year dynamically
    current_year = datetime.now().year
    grad_year_match = re.search(r"(20\d{2})", text)

    recent_grad = False
    if grad_year_match:
        year = int(grad_year_match.group(1))
        if current_year - year <= 3:
            recent_grad = True

    # Conflict rules
    if exp >= 5 and (is_current_student or recent_grad):
        return True

    if exp >= 3 and is_current_student:
        return True

    return False