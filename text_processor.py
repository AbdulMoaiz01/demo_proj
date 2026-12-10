
import re
import unicodedata

from types import MappingProxyType

WORD_VARIATIONS = MappingProxyType({
    "programs": "program",
    "programming": "program",
    "programmed": "program",
    "programmer": "program",
    "programmers": "program",

    "development": "develop",
    "developments": "develop",
    "developing": "develop",
    "developed": "develop",
    "developer": "develop",
    "developers": "develop",

    "searching": "search",
    "searched": "search",
    "searches": "search",

    "studies": "study",
    "studying": "study",
    "studied": "study"
})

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

    if any(
        len(keyword.split()) != 1
        for keyword in keywords
    ):

        raise ValueError("Enter single-word keywords only")

    if any(
        keyword.upper() in ("AND", "OR")
        for keyword in keywords
    ):

        raise ValueError("Invalid Boolean query")

    return list(
        dict.fromkeys(
            map(normalize_text, keywords)
        )
    )

def validate_boolean_query(query, operator):

    try:

        extract_keywords(query, operator)

        return True

    except ValueError:

        return False

def advanced_normalize(text):

    text = unicodedata.normalize(
        "NFKD", text.casefold()
    )

    return "".join(
        character
        for character in text
        if not unicodedata.combining(character)
    )

def tokenize(text):

    text = advanced_normalize(text)

    return re.findall(r"\b[^\W_]+\b", text)

def stem_word(word):

    word = advanced_normalize(word)

    if word in WORD_VARIATIONS:

        return WORD_VARIATIONS[word]

    if len(word) > 4 and word.endswith("ies"):

        return word[:-3] + "y"

    if len(word) > 5 and word.endswith("ing"):

        return word[:-3]

    if len(word) > 4 and word.endswith("ed"):

        return word[:-2]

    if (
        len(word) > 3
        and word.endswith("s")
        and not word.endswith(("ss", "us", "is"))
    ):

        return word[:-1]

    return word

def process_advanced_text(text):

    return list(
        map(stem_word, tokenize(text))
    )