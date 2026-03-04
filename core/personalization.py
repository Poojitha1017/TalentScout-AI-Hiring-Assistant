def personalize_response(base_response, sentiment):
    if sentiment == "NEGATIVE":
        return "I understand this may feel overwhelming.\n\n" + base_response
    elif sentiment == "POSITIVE":
        return "Great enthusiasm!\n\n" + base_response
    return base_response