# Final Testing and Refactoring Report

## 1. Project Information

**Project:** Document Content Search & Retrieval System  
**Course:** Software Construction and Development  
**Team Members:** Abdul Moaiz and Abdullah  
**Programming Language:** Python  
**Programming Paradigm:** Functional Programming

## 2. Testing Objectives

The objective of final testing is to verify the functional requirements, identify software defects, evaluate performance and ensure that refactoring does not negatively affect existing functionality.

## 3. Testing Techniques

- Unit Testing
- Integration Testing
- Boundary Testing
- Regression Testing
- Performance Testing
- User Acceptance Testing

## 4. Code Review and Refactoring

The search engine and text processing modules were selected for refactoring to reduce code duplication, improve modularity, eliminate unnecessary computations and increase maintainability.

The proposed refactoring includes reusable result creation, centralized search validation, search function selection, reusable preview extraction and read-only word variation configuration.

## 5. Automated Testing Summary

| Category | Planned Tests |
|---|---:|
| Document Reader | 9 |
| Search Engine | 14 |
| Result Handler | 8 |
| Integration Testing | 7 |
| Boundary Testing | 8 |
| P2 Features | 17 |
| P3 Features | 20 |
| Refactoring | 6 |
| Total | 89 |

Actual executed tests: Pending

Passed tests: Pending

Failed tests: Pending

Execution time: Pending

## 6. Defect Identification and Resolution

| Defect | Cause | Proposed Resolution |
|---|---|---|
| Missing docx module | Dependency unavailable in selected Python environment | Install python-docx in the correct environment |
| Invalid DOCX file | File is not a valid DOCX archive | Use a genuine Word document and handle unreadable files |
| Boolean keyword test failures | Missing normalization and duplicate removal | Restore casefold normalization and keyword deduplication |

## 7. Performance Testing

The performance benchmark evaluates keyword, phrase, AND, OR and advanced searches using collections of 10, 100, 500 and 1000 generated documents.

Metrics include execution time, occurrence counts, processing speed and peak traced memory allocation.

Actual benchmark results: Pending execution.

## 8. Acceptance Testing

Twenty manual acceptance test cases are planned to verify document loading, searching, ranking, filtering, search history, error handling and application termination.

Passed: Pending

Failed: Pending

## 9. Functional Programming Verification

The application uses pure functions, higher-order functions, lambda expressions, function composition, immutable list updates, read-only configuration and reusable modules.

External operations such as file reading and console input/output are separated from the functional search core.

## 10. Conclusion

The implementation of the P1, P2 and P3 features has been prepared. Final software acceptance and release approval are subject to successful regression testing, performance evaluation and user acceptance testing.
