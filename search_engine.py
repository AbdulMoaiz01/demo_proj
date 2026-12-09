
import re

from text_processor import (
    normalize_text,
    clean_query,
    validate_query,
    extract_keywords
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

    counts = list(
        map(
            lambda keyword: search_keyword(
                text, keyword
            ),
            keywords
        )
    )

    return sum(counts)


def generate_preview(text, keywords, context=45):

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

    start = max(0, match.start() - context)

    end = min(
        len(text),
        match.end() + context
    )

    preview = text[start:end]

    preview = " ".join(preview.split())

    if start > 0:
        preview = "..." + preview

    if end < len(text):
        preview += "..."

    return preview


def search_documents(documents, query, mode="keyword"):

    if not validate_query(query):
        raise ValueError("Search query cannot be empty")

    query = clean_query(query)

    if mode not in ("keyword", "phrase", "and", "or"):
        raise ValueError("Invalid search mode")

    if mode == "keyword" and len(query.split()) != 1:
        raise ValueError("Use phrase search for multiple words")

    if mode in ("and", "or"):

        keywords = extract_keywords(query, mode)

        search_function = (
            search_and if mode == "and" else search_or
        )

        results = map(
            lambda document: {
                "filename": document["filename"],
                "occurrences": search_function(
                    document["content"], keywords
                ),
                "preview": generate_preview(
                    document["content"], keywords
                )
            },
            documents
        )

    else:

        results = map(
            lambda document: {
                "filename": document["filename"],
                "occurrences": count_occurrences(
                    document["content"], query, mode
                ),
                "preview": generate_preview(
                    document["content"], [query]
                )
            },
            documents
        )

    matching_results = filter(
        lambda result: result["occurrences"] > 0,
        results
    )

    return list(matching_results)
