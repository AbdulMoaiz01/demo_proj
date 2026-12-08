
def normalize_text(text):
    return text.casefold()


def clean_query(query):
    return query.strip()


def validate_query(query):
    return bool(clean_query(query))
