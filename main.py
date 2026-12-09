
from document_reader import (
    validate_folder,
    get_supported_files,
    load_documents
)

from search_engine import search_documents

from result_handler import display_results


def display_title():

    print("=" * 55)
    print("DOCUMENT CONTENT SEARCH & RETRIEVAL SYSTEM")
    print("Version 1.1.0")
    print("=" * 55)


def display_menu():

    print("\n========== MAIN MENU ==========")
    print("1. Keyword Search")
    print("2. Phrase Search")
    print("3. AND Search")
    print("4. OR Search")
    print("5. Change Document Folder")
    print("6. Exit")
    print("===============================")


def get_folder_path():

    while True:

        folder_path = input(
            "\nEnter document folder path "
            "(or press Enter for documents): "
        ).strip()

        if not folder_path:
            folder_path = "documents"

        if validate_folder(folder_path):
            return folder_path

        print("Invalid folder path. Please try again.")


def prepare_documents(folder_path):

    try:
        files = get_supported_files(folder_path)

    except OSError as error:
        print(f"Unable to access folder: {error}")
        return []

    if not files:
        print("No supported documents found.")
        return []

    documents = load_documents(files)

    print("\nSupported files:", len(files))
    print("Documents loaded:", len(documents))
    print("Unreadable files:", len(files) - len(documents))

    return documents


def run_search(documents, mode):

    if not documents:
        print("No readable documents available.")
        return

    if mode == "and":
        print("\nExample: Python AND Software")

    elif mode == "or":
        print("\nExample: Python OR Java")

    query = input("\nEnter search query: ")

    try:

        results = search_documents(
            documents, query, mode
        )

        display_results(
            results, len(documents)
        )

    except ValueError as error:

        print(f"Search error: {error}")


def main():

    display_title()

    folder_path = get_folder_path()

    documents = prepare_documents(folder_path)

    search_modes = {
        "1": "keyword",
        "2": "phrase",
        "3": "and",
        "4": "or"
    }

    while True:

        print("\nCurrent folder:", folder_path)

        display_menu()

        choice = input(
            "Enter your choice: "
        ).strip()

        if choice in search_modes:

            run_search(
                documents,
                search_modes[choice]
            )

        elif choice == "5":

            folder_path = get_folder_path()

            documents = prepare_documents(folder_path)

        elif choice == "6":

            print("\nThank you for using our system.")
            break

        else:

            print("Invalid choice. Please try again.")


if __name__ == "__main__":

    try:
        main()

    except (KeyboardInterrupt, EOFError):
        print("\nApplication closed.")
