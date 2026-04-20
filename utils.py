def improve_query(query):
    return f"Explain clearly with examples: {query}"


def clean_output(response):
    text = str(response).strip()

    # ❗ remove ONLY obvious junk phrases
    remove_phrases = [
        "according to the context",
        "based on the context",
        "according to the given context",
        "based on the given context",
    ]

    for phrase in remove_phrases:
        text = text.replace(phrase, "")
        text = text.replace(phrase.capitalize(), "")

    # ❗ clean spacing only (NO aggressive cutting)
    text = " ".join(text.split())

    return text