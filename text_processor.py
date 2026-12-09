
import re


def normalize_text(text):
    return text.casefold()


def clean_query(query):
    return query.strip()


def validate_query(query):
    return bool(clean_query(query))


def extract_keywords(query, operator):

    operator = operator.upper()

    if operator not in ("AND", "OR"):
        raise ValueError("Invalid Boolean operator")

    pattern = r"\b" + operator + r"\b"

    keywords = re.split(
        pattern,
        query,
        flags=re.IGNORECASE
    )

    keywords = list(map(clean_query, keywords))

    if len(keywords) < 2:
        raise ValueError(
            f"Enter at least two keywords separated by {operator}"
        )

    if any(not keyword for keyword in keywords):
        raise ValueError("Missing keyword")

    if any(len(keyword.split()) != 1 for keyword in keywords):
        raise ValueError("Enter single-word keywords only")

    if any(
        keyword.upper() in ("AND", "OR")
        for keyword in keywords
    ):
        raise ValueError("Invalid Boolean query")

    return list(dict.fromkeys(
        map(normalize_text, keywords)
    ))


def validate_boolean_query(query, operator):

    try:
        extract_keywords(query, operator)
        return True

    except ValueError:
        return False
