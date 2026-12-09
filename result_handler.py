
from functools import reduce


def calculate_total_matches(results):

    return reduce(
        lambda total, result: total + result["occurrences"],
        results,
        0
    )


def generate_summary(results, total_documents):

    return {
        "documents_searched": total_documents,
        "matching_documents": len(results),
        "total_occurrences": calculate_total_matches(results)
    }


def rank_results(results):

    return sorted(
        results,
        key=lambda result: (
            -result["occurrences"],
            result["filename"].casefold()
        )
    )


def format_results(results):

    if not results:
        return "No matching documents found."

    filename_width = max(
        25,
        max(len(result["filename"]) for result in results)
    )

    header = (
        f"{'Rank':<6}"
        f"{'Filename':<{filename_width}}"
        f"{'Occurrences':>15}"
    )

    separator = "-" * len(header)

    rows = [
        f"{index:<6}"
        f"{result['filename']:<{filename_width}}"
        f"{result['occurrences']:>15}"

        for index, result in enumerate(results, start=1)
    ]

    return "\n".join([header, separator] + rows)


def format_previews(results):

    previews = [
        f"{result['filename']}\n"
        f"{result.get('preview', '')}\n"

        for result in results
        if result.get("preview")
    ]

    return "\n".join(previews)


def display_results(results, total_documents):

    ranked_results = rank_results(results)

    print("\n" + "=" * 55)
    print("SEARCH RESULTS")
    print("=" * 55)

    print(format_results(ranked_results))

    summary = generate_summary(
        ranked_results, total_documents
    )

    print("\n" + "-" * 55)

    print(
        "Documents searched:",
        summary["documents_searched"]
    )

    print(
        "Matching documents:",
        summary["matching_documents"]
    )

    print(
        "Total occurrences:",
        summary["total_occurrences"]
    )

    print("-" * 55)

    previews = format_previews(ranked_results)

    if previews:

        print("\nTEXT PREVIEWS")
        print("=" * 55)

        print(previews)
