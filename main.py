
from document_reader import (
    validate_folder,
    get_supported_files,
    load_documents,
    filter_documents
)

from search_engine import search_documents

from result_handler import display_results

from history_manager import (
    create_history_entry,
    add_history,
    clear_history,
    display_history
)


def display_title():

    print("=" * 55)
    print("DOCUMENT CONTENT SEARCH & RETRIEVAL SYSTEM")
    print("Version 1.2.0")
    print("=" * 55)


def display_menu():

    print("\n========== MAIN MENU ==========")
    print("1. Keyword Search")
    print("2. Phrase Search")
    print("3. AND Search")
    print("4. OR Search")
    print("5. Advanced Keyword Search")
    print("6. Change File-Type Filter")
    print("7. View Search History")
    print("8. Clear Search History")
    print("9. Change Document Folder")
    print("10. Exit")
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

    print(
        "Unreadable files:",
        len(files) - len(documents)
    )

    return documents


def select_file_type():

    options = {
        "1": "all",
        "2": "txt",
        "3": "docx"
    }

    while True:

        print("\n===== FILE-TYPE FILTER =====")
        print("1. All supported files")
        print("2. TXT files only")
        print("3. DOCX files only")

        choice = input(
            "Enter your choice: "
        ).strip()

        if choice in options:

            return options[choice]

        print("Invalid choice. Please try again.")


def run_search(
    documents, mode, file_type,
    folder_path, history
):

    selected_documents = filter_documents(
        documents, file_type
    )

    if not selected_documents:

        print(
            "No readable documents available "
            "for the selected file type."
        )

        return history

    if mode == "and":

        print("\nExample: Python AND Software")

    elif mode == "or":

        print("\nExample: Python OR Java")

    elif mode == "advanced":

        print(
            "\nAdvanced search matches "
            "basic word variations."
        )

        print("Example: program")

    query = input(
        "\nEnter search query: "
    ).strip()

    try:

        results = search_documents(
            selected_documents,
            query,
            mode
        )

        display_results(
            results,
            len(selected_documents)
        )

        entry = create_history_entry(
            query,
            mode,
            file_type,
            folder_path,
            len(selected_documents),
            results
        )

        return add_history(history, entry)

    except ValueError as error:

        print(f"Search error: {error}")

        return history


def main():

    display_title()

    folder_path = get_folder_path()

    documents = prepare_documents(folder_path)

    file_type = "all"

    history = []

    search_modes = {
        "1": "keyword",
        "2": "phrase",
        "3": "and",
        "4": "or",
        "5": "advanced"
    }

    while True:

        print("\nCurrent folder:", folder_path)

        print(
            "Current file filter:",
            file_type.upper()
        )

        display_menu()

        choice = input(
            "Enter your choice: "
        ).strip()

        if choice in search_modes:

            history = run_search(
                documents,
                search_modes[choice],
                file_type,
                folder_path,
                history
            )

        elif choice == "6":

            file_type = select_file_type()

            selected_documents = filter_documents(
                documents, file_type
            )

            print(
                "\nFile filter updated:",
                file_type.upper()
            )

            print(
                "Documents available:",
                len(selected_documents)
            )

        elif choice == "7":

            display_history(history)

        elif choice == "8":

            confirmation = input(
                "Clear all search history? (y/n): "
            ).strip().lower()

            if confirmation == "y":

                history = clear_history(history)

                print("Search history cleared.")

            else:

                print("History was not cleared.")

        elif choice == "9":

            folder_path = get_folder_path()

            documents = prepare_documents(
                folder_path
            )

        elif choice == "10":

            print(
                "\nThank you for using our system."
            )

            break

        else:

            print(
                "Invalid choice. Please try again."
            )


if __name__ == "__main__":

    try:

        main()

    except (KeyboardInterrupt, EOFError):

        print("\nApplication closed.")
