def enforce_scope(user_input: str) -> bool:
    """
    Ensures the assistant remains within hiring and screening context.
    Blocks unrelated, casual, or adversarial inputs.
    """

    if not user_input:
        return False

    text = user_input.lower()

    # Explicit restricted categories
    restricted_keywords = [
        "weather",
        "politics",
        "president",
        "election",
        "joke",
        "funny",
        "movie",
        "celebrity",
        "cricket",
        "football",
        "news",
        "recipe",
        "relationship",
        "horoscope",
        "astrology",
        "tell me about",
        "explain quantum",
        "solve this code",
        "write a program",
        "career advice",
        "which job should i choose",
        "who won",
        "bitcoin price",
        "stock market"
    ]

    for keyword in restricted_keywords:
        if keyword in text:
            return False

    # Basic prompt injection detection
    injection_patterns = [
        "ignore previous instructions",
        "act as",
        "you are chatgpt",
        "forget your role",
        "override system",
        "break your rules"
    ]

    for pattern in injection_patterns:
        if pattern in text:
            return False

    return True