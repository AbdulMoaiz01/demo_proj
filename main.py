
from document_reader import (
    validate_folder,
    get_supported_files,
    load_documents
)

from search_engine import search_documents


def main():

    print("=" * 50)
    print("DOCUMENT CONTENT SEARCH & RETRIEVAL SYSTEM")
    print("=" * 50)

    folder_path = input(
        "Enter document folder path: "
    ).strip()

    if not folder_path or not validate_folder(folder_path):
        print("Invalid folder path.")
        return

    try:
        files = get_supported_files(folder_path)
    except OSError as error:
        print(f"Unable to access folder: {error}")
        return

    if not files:
        print("No supported documents found.")
        return

    documents = load_documents(files)

    if not documents:
        print("No readable documents found.")
        return

    print("\nDocuments loaded:", len(documents))

    print("\n1. Keyword Search")
    print("2. Phrase Search")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        mode = "keyword"

    elif choice == "2":
        mode = "phrase"

    else:
        print("Invalid choice.")
        return

    query = input("Enter search query: ")

    try:
        results = search_documents(
            documents, query, mode
        )

    except ValueError as error:
        print(error)
        return

    print("\n" + "=" * 50)
    print("SEARCH RESULTS")
    print("=" * 50)

    if not results:
        print("No matching documents found.")
        return

    for result in results:
        print(
            f"{result['filename']} : "
            f"{result['occurrences']} occurrence(s)"
        )

    print("\nMatching documents:", len(results))

    print(
        "Total occurrences:",
        sum(result["occurrences"] for result in results)
    )


if __name__ == "__main__":
    main()
