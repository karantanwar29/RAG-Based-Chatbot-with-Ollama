blocked_keywords = ["hack", "illegal", "bomb"]

def guardrail_check(query):
    for word in blocked_keywords:
        if word in query.lower():
            return False
    return True