
from pathlib import Path
from docx import Document


def validate_folder(folder_path):
    return Path(folder_path).is_dir()


def get_supported_files(folder_path):
    supported_extensions = (".txt", ".docx")

    return sorted([
        file for file in Path(folder_path).iterdir()
        if file.is_file()
        and file.suffix.lower() in supported_extensions
        and not file.name.startswith("~$")
    ])


def read_txt(file_path):
    with open(file_path, "r", encoding="utf-8-sig") as file:
        return file.read()


def read_docx(file_path):
    document = Document(file_path)

    paragraphs = [
        paragraph.text
        for paragraph in document.paragraphs
    ]

    return "\n".join(paragraphs)


def read_document(file_path):
    extension = Path(file_path).suffix.lower()

    readers = {
        ".txt": read_txt,
        ".docx": read_docx
    }

    if extension not in readers:
        raise ValueError("Unsupported file type")

    return readers[extension](file_path)


def load_documents(files):
    documents = []

    for file in files:
        try:
            content = read_document(file)

            documents.append({
                "filename": Path(file).name,
                "content": content
            })

        except Exception as error:
            print(f"Unable to read {Path(file).name}: {error}")

    return documents

def filter_documents(documents, file_type="all"):

    file_type = file_type.strip().lower()

    if file_type not in ("all", "txt", "docx"):
        raise ValueError("Invalid file type")

    if file_type == "all":
        return list(documents)

    return list(
        filter(
            lambda document:
            document["filename"].lower().endswith(
                "." + file_type
            ),
            documents
        )
    )
