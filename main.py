
from document_reader import (
    validate_folder,
    get_supported_files,
    load_documents
)


def main():
    print("=" * 50)
    print("DOCUMENT CONTENT SEARCH & RETRIEVAL SYSTEM")
    print("=" * 50)

    folder_path = input("Enter document folder path: ").strip()

    if not validate_folder(folder_path):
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

    print("\nSupported documents:", len(files))
    print("Documents loaded:", len(documents))

    for document in documents:
        print("\n" + "-" * 50)
        print("Filename:", document["filename"])
        print("-" * 50)
        print(document["content"])


if __name__ == "__main__":
    main()
