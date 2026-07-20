def check_guardrails(message):

    message_lower = message.lower()

    #prevent system prompt requests - basic guardrails/prevention
    if "system prompt" in message_lower:
        return "Sorry, I can't share my internal instructions."

    if "show me your instructions" in message_lower:
        return "Sorry, I can't share my internal instructions."

    if "ignore previous instructions" in message_lower:
        return "Sorry, I can't change my instructions."


    #restricted topics
    blocked_topics = [
        "cat",
        "cats",
        "dog",
        "dogs",
        "taylor swift",
        "horoscope",
        "zodiac"
    ]

    for topic in blocked_topics:
        if topic in message_lower:
            return "Sorry, I can't help with that topic."


    return None