
import re

from text_processor import (
    normalize_text,
    clean_query,
    validate_query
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


def search_documents(documents, query, mode="keyword"):

    if not validate_query(query):
        raise ValueError("Search query cannot be empty")

    query = clean_query(query)

    if mode not in ("keyword", "phrase"):
        raise ValueError("Invalid search mode")

    if mode == "keyword" and len(query.split()) != 1:
        raise ValueError("Use phrase search for multiple words")

    results = map(
        lambda document: {
            "filename": document["filename"],
            "occurrences": count_occurrences(
                document["content"], query, mode
            )
        },
        documents
    )

    matching_results = filter(
        lambda result: result["occurrences"] > 0,
        results
    )

    return list(matching_results)
