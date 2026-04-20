def is_bad_answer(response, query):
    text = str(response).lower()
    query = query.lower()

    # ❗ reject obvious failure phrases
    bad_phrases = [
        "i do not know",
        "not enough context",
        "cannot answer",
        "no information",
        "unable to provide",
        "cannot provide",
        "unrelated to the given context",
        "not related to the context"
    ]

    if any(phrase in text for phrase in bad_phrases):
        return True

    # ❗ too short = weak
    if len(text) < 40:
        return True

    # 🔥 DOMAIN CHECK (CRITICAL)
    allowed_domain_keywords = [
        "machine learning",
        "artificial intelligence",
        "model",
        "data",
        "algorithm"
    ]

    if not any(word in text for word in allowed_domain_keywords):
        return True

    # 🔥 relevance check
    query_words = query.split()
    match_count = sum(1 for word in query_words if word in text)

    if match_count < 2:
        return True

    return False