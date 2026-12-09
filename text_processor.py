
import re
import unicodedata


def normalize_text(text):

    return text.lower()


def clean_query(query):

    return " ".join(query.strip().split())


def validate_query(query):

    return bool(clean_query(query))


def extract_keywords(query, mode):

    mode = mode.lower()

    if mode not in ("and", "or"):
        raise ValueError("Invalid Boolean search mode")

    operator = r"\s+" + mode + r"\s+"

    keywords = re.split(
        operator,
        query.strip(),
        flags=re.IGNORECASE
    )

    keywords = list(map(clean_query, keywords))

    if len(keywords) < 2 or not all(keywords):
        raise ValueError(
            f"Enter at least two keywords separated by {mode.upper()}"
        )

    if any(
        len(keyword.split()) != 1
        for keyword in keywords
    ):
        raise ValueError("Invalid Boolean search query")

    return keywords


def validate_boolean_query(query, mode):

    try:

        extract_keywords(query, mode)

        return True

    except ValueError:

        return False


def advanced_normalize(text):

    text = unicodedata.normalize(
        "NFKD", text.casefold()
    )

    text = "".join(
        character
        for character in text
        if not unicodedata.combining(character)
    )

    return text


def tokenize(text):

    text = advanced_normalize(text)

    return re.findall(r"\b[^\W_]+\b", text)


def stem_word(word):

    word = advanced_normalize(word)

    word_variations = {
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
    }

    if word in word_variations:

        return word_variations[word]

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

    words = tokenize(text)

    return list(map(stem_word, words))
