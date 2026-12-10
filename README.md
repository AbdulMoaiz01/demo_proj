# Document Content Search & Retrieval System

## Project Overview

A Python-based command-line application that allows users to search keywords and phrases across multiple TXT and Microsoft Word documents using functional programming techniques.

## Team Members

- Abdul Moaiz
- Abdullah

## Course

Software Construction and Development (SCD)

## P1 Features

- Document folder selection
- TXT and DOCX document reading
- Keyword searching
- Exact phrase searching
- Case-insensitive searching
- Occurrence counting
- Formatted search results
- Continuous searching
- Folder-changing functionality
- Error handling

## Functional Programming Concepts

- Pure functions
- Immutability
- First-class functions
- Higher-order functions
- Lambda functions
- Function composition
- map()
- filter()
- reduce()

## Technologies

- Python
- Visual Studio Code
- python-docx
- unittest
- Git and GitHub

## Installation

Install project dependencies:

`python -m pip install -r requirements.txt`

## Run Application

`python main.py`

## Run Automated Tests

`python -m unittest discover -s tests -v`

## Run Performance Testing

`python performance_test.py`

## Project Structure

- main.py — Application controller
- document_reader.py — Document reading
- text_processor.py — Text processing
- search_engine.py — Search functionality
- result_handler.py — Result formatting and summary
- performance_test.py — Performance testing
- documents/ — Sample documents
- tests/ — Automated tests
- docs/ — Project documentation

## Testing

The P1 implementation includes 46 automated test cases and 13 planned manual system test cases.

## Current Limitations

- Supports TXT and DOCX files only.
- TXT files must use UTF-8 encoding.
- Searches the selected folder without traversing subfolders.
- DOCX extraction supports ordinary paragraphs.
- Documents are loaded into memory.
- Advanced searching and ranking are planned for later releases.

## Version

Target release: v1.0.0

## Upcoming Features

- AND/OR searching
- Relevance ranking
- Text previews

The project follows an Agile and iterative development approach.
