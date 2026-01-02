import re

def find_exact_span(text, phrase):
    """
    Case-insensitive match, but returns the EXACT substring
    from the original text (required for gold match).
    """
    match = re.search(re.escape(phrase), text, flags=re.IGNORECASE)
    if match:
        return text[match.start():match.end()]
    return None

def has_negation(text):
    negations = ["not", "didn't", "didnt", "never", "no"]
    text = text.lower()
    return any(n in text for n in negations)
