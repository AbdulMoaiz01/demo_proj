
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

def search_advanced(text, query):

    query_words = tokenize(query)

    if len(query_words) != 1:
        raise ValueError(
            "Enter a single word for advanced search"
        )

    keyword = stem_word(query_words[0])

    words = process_advanced_text(text)

    return words.count(keyword)


def generate_advanced_preview(text, query, context=45):

    query_words = tokenize(query)

    if len(query_words) != 1:
        return ""

    keyword = stem_word(query_words[0])

    matches = re.finditer(
        r"\b[^\W_]+\b", text
    )

    for match in matches:

        if stem_word(match.group()) == keyword:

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

    return ""


def search_documents(documents, query, mode="keyword"):

    if not validate_query(query):
        raise ValueError("Search query cannot be empty")

    query = clean_query(query)

    valid_modes = (
        "keyword",
        "phrase",
        "and",
        "or",
        "advanced"
    )

    if mode not in valid_modes:
        raise ValueError("Invalid search mode")

    if mode == "keyword" and len(query.split()) != 1:
        raise ValueError(
            "Use phrase search for multiple words"
        )

    if mode == "advanced":

        if len(tokenize(query)) != 1:
            raise ValueError(
                "Enter a single word for advanced search"
            )

        results = map(
            lambda document: {
                "filename": document["filename"],

                "occurrences": search_advanced(
                    document["content"], query
                ),

                "preview": generate_advanced_preview(
                    document["content"], query
                )
            },
            documents
        )

    elif mode in ("and", "or"):

        keywords = extract_keywords(query, mode)

        search_function = (
            search_and if mode == "and"
            else search_or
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
