# P1 Software Testing Report

## 1. Project Information

**Project:** Document Content Search & Retrieval System

**Course:** Software Construction and Development

**Team Members:** Abdul Moaiz and Abdullah

**Target Version:** v1.0.0

**Programming Paradigm:** Functional Programming

## 2. Testing Objective

The objective of testing is to verify the correctness, reliability, usability and performance of the essential P1 functionalities of the Document Content Search & Retrieval System.

## 3. Testing Environment

- Programming Language: Python
- Development Environment: Visual Studio Code
- Operating System: Windows
- Testing Framework: unittest
- External Dependency: python-docx
- Version Control: Git and GitHub

## 4. Testing Summary

| Testing Type | Total Cases | Passed | Failed |
|---|---:|---:|---:|
| Document Reader Unit Testing | 9 | Pending | Pending |
| Search Engine Unit Testing | 14 | Pending | Pending |
| Result Handler Unit Testing | 8 | Pending | Pending |
| Integration Testing | 7 | Pending | Pending |
| Boundary Testing | 8 | Pending | Pending |
| System Testing | 13 | Pending | Pending |
| Total | 59 | Pending | Pending |

## 5. Performance Testing

The search engine is evaluated using synthetic document collections of 10, 100, 500 and 1,000 documents.

Actual execution times will be recorded after executing the performance testing script.

## 6. Defect Identification

**Defect ID:** BUG-001

**Description:** ModuleNotFoundError: No module named 'docx'.

**Cause:** The required library was unavailable in the selected Python environment.

**Corrective Action:** Install python-docx in the correct Python interpreter.

**Status:** Verification required.

**Defect ID:** BUG-002

**Description:** Unable to read sample3.docx: File is not a zip file.

**Cause:** The sample file was not a valid DOCX container.

**Corrective Action:** Regenerate the sample document using the python-docx library.

**Status:** Verification required.

## 7. Acceptance Testing

All essential P1 functional requirements must be verified through manual and automated testing before release approval.

## 8. Conclusion

The P1 implementation has been prepared for testing. The application will be approved for version v1.0.0 after all required test cases have passed and any critical defects have been resolved.

## 9. Release Approval

Abdul Moaiz: Pending

Abdullah: Pending
