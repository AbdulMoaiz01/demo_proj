
from datetime import datetime


def create_history_entry(
    query, mode, file_type, folder_path,
    total_documents, results
):

    return {
        "query": query,
        "mode": mode,
        "file_type": file_type,
        "folder": folder_path,
        "documents_searched": total_documents,
        "matching_documents": len(results),
        "total_occurrences": sum(
            map(
                lambda result: result["occurrences"],
                results
            )
        ),
        "timestamp": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    }


def add_history(history, entry):

    return history + [entry]


def clear_history(history):

    return []


def format_history(history):

    if not history:
        return "No search history available."

    entries = [
        f"\nSearch No: {index}\n"
        f"Query: {entry['query']}\n"
        f"Mode: {entry['mode'].upper()}\n"
        f"Folder: {entry['folder']}\n"
        f"File Type: {entry['file_type'].upper()}\n"
        f"Documents Searched: {entry['documents_searched']}\n"
        f"Matching Documents: {entry['matching_documents']}\n"
        f"Total Occurrences: {entry['total_occurrences']}\n"
        f"Time: {entry['timestamp']}\n"
        + "-" * 45

        for index, entry in enumerate(history, start=1)
    ]

    return "\n".join(entries)


def display_history(history):

    print("\n" + "=" * 45)
    print("SEARCH HISTORY")
    print("=" * 45)

    print(format_history(history))

    print("\nTotal searches:", len(history))
