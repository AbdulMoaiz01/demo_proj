
import re

from text_processor import (
    normalize_text,
    clean_query,
    validate_query,
    extract_keywords,
    tokenize,
    stem_word,
    process_advanced_text
)

PREVIEW_CONTEXT = 45

VALID_SEARCH_MODES = (
    "keyword",
    "phrase",
    "and",
    "or",
    "advanced"
)

def search_keyword(text, keyword):

    text = normalize_text(text)
    keyword = normalize_text(clean_query(keyword))

    if not keyword:
        return 0

    pattern = r"\b" + re.escape(keyword) + r"\b"

    return len(re.findall(pattern, text))

def search_phrase(text, phrase):

    text = normalize_text(text)
    phrase = normalize_text(clean_query(phrase))

    if not phrase:
        return 0

    return text.count(phrase)

def count_occurrences(text, query, mode="keyword"):

    search_methods = {
        "keyword": search_keyword,
        "phrase": search_phrase
    }

    if mode not in search_methods:
        raise ValueError("Invalid search mode")

    return search_methods[mode](text, query)

def search_and(text, keywords):

    counts = list(
        map(
            lambda keyword: search_keyword(
                text, keyword
            ),
            keywords
        )
    )

    if counts and all(count > 0 for count in counts):
        return sum(counts)

    return 0

def search_or(text, keywords):

    return sum(
        map(
            lambda keyword: search_keyword(
                text, keyword
            ),
            keywords
        )
    )

def search_advanced(text, query):

    query_words = tokenize(query)

    if len(query_words) != 1:
        raise ValueError(
            "Enter a single word for advanced search"
        )

    keyword = stem_word(query_words[0])

    words = process_advanced_text(text)

    return words.count(keyword)

def extract_preview(text, match, context):

    start = max(
        0, match.start() - context
    )

    end = min(
        len(text),
        match.end() + context
    )

    preview = " ".join(
        text[start:end].split()
    )

    if start > 0:
        preview = "..." + preview

    if end < len(text):
        preview += "..."

    return preview

def generate_preview(
    text, keywords, context=PREVIEW_CONTEXT
):

    if not keywords:
        return ""

    pattern = "|".join(
        map(re.escape, keywords)
    )

    match = re.search(
        pattern,
        text,
        flags=re.IGNORECASE
    )

    if not match:
        return ""

    return extract_preview(
        text, match, context
    )

def generate_advanced_preview(
    text, query, context=PREVIEW_CONTEXT
):

    query_words = tokenize(query)

    if len(query_words) != 1:
        return ""

    keyword = stem_word(query_words[0])

    matches = re.finditer(
        r"\b[^\W_]+\b", text
    )

    for match in matches:

        if stem_word(match.group()) == keyword:

            return extract_preview(
                text, match, context
            )

    return ""

def create_search_result(
    document, search_function, preview_function
):

    content = document["content"]

    occurrences = search_function(content)

    if occurrences == 0:
        return None

    return {
        "filename": document["filename"],
        "occurrences": occurrences,
        "preview": preview_function(content)
    }

def validate_search_input(query, mode):

    if not validate_query(query):
        raise ValueError("Search query cannot be empty")

    if mode not in VALID_SEARCH_MODES:
        raise ValueError("Invalid search mode")

    query = clean_query(query)

    if mode == "keyword" and len(query.split()) != 1:

        raise ValueError(
            "Use phrase search for multiple words"
        )

    if mode == "advanced" and len(tokenize(query)) != 1:

        raise ValueError(
            "Enter a single word for advanced search"
        )

    return query

def get_search_functions(query, mode):

    if mode == "advanced":

        return (
            lambda text: search_advanced(text, query),
            lambda text: generate_advanced_preview(
                text, query
            )
        )

    if mode in ("and", "or"):

        keywords = extract_keywords(query, mode)

        boolean_function = (
            search_and if mode == "and"
            else search_or
        )

        return (
            lambda text: boolean_function(
                text, keywords
            ),
            lambda text: generate_preview(
                text, keywords
            )
        )

    return (
        lambda text: count_occurrences(
            text, query, mode
        ),
        lambda text: generate_preview(
            text, [query]
        )
    )

def search_documents(documents, query, mode="keyword"):

    query = validate_search_input(query, mode)

    search_function, preview_function = (
        get_search_functions(query, mode)
    )

    results = map(
        lambda document: create_search_result(
            document,
            search_function,
            preview_function
        ),
        documents
    )

    return list(
        filter(
            lambda result: result is not None,
            results
        )
    )