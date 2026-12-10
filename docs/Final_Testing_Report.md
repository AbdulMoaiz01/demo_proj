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

### 7.1 Objective

The objective of performance testing is to evaluate the execution speed, memory allocation, search accuracy and scalability of the Document Content Search & Retrieval System.

### 7.2 Testing Methodology

Performance testing was conducted using four document collection sizes: 10, 100, 500 and 1000 documents.

Five search modes were evaluated:

- Keyword Search
- Phrase Search
- AND Search
- OR Search
- Advanced Keyword Search

A total of 20 benchmark cases were executed. Execution time was measured using the median of five runs, while peak Python memory allocation was measured using tracemalloc.

### 7.3 Execution Time Results

| Documents | Keyword (s) | Phrase (s) | AND (s) | OR (s) | Advanced (s) |
|---|---:|---:|---:|---:|---:|
| 10 | 0.000384 | 0.000053 | 0.000732 | 0.000704 | 0.004976 |
| 100 | 0.003720 | 0.000526 | 0.016816 | 0.020983 | 0.056574 |
| 500 | 0.021419 | 0.003163 | 0.038237 | 0.036525 | 0.256728 |
| 1000 | 0.042596 | 0.005439 | 0.077693 | 0.078759 | 0.609875 |

### 7.4 Memory Allocation Results

| Documents | Keyword | Phrase | AND | OR | Advanced |
|---|---:|---:|---:|---:|---:|
| 10 | 0.0069 | 0.0050 | 0.0076 | 0.0074 | 0.0331 |
| 100 | 0.0228 | 0.0259 | 0.0228 | 0.0228 | 0.0479 |
| 500 | 0.1732 | 0.1885 | 0.1732 | 0.1732 | 0.1886 |
| 1000 | 0.3607 | 0.3913 | 0.3607 | 0.3607 | 0.3913 |

All memory values are expressed in MiB.

### 7.5 Search Throughput

| Search Mode | Documents per Second |
|---|---:|
| Keyword Search | 23476.22 |
| Phrase Search | 183853.95 |
| AND Search | 12871.24 |
| OR Search | 12696.91 |
| Advanced Search | 1639.68 |

The throughput results were obtained using a collection of 1000 documents.

### 7.6 Search Accuracy

All 20 benchmark cases returned the expected occurrence counts and matching document counts for the generated test dataset.

Advanced search successfully identified 80000 occurrences across 1000 documents in 0.609875 seconds.

### 7.7 Performance Findings

- All 20 benchmark cases completed successfully.
- All five search modes processed 1000 generated documents in less than one second.
- Phrase search achieved the fastest execution time.
- Advanced search required additional processing because of normalization, tokenization and stemming.
- Maximum peak traced memory allocation was 0.3913 MiB.
- Execution time generally increased with document collection size.
- The system demonstrated efficient performance under the tested workloads.

### 7.8 Testing Limitations

The benchmark used generated documents with identical content already loaded into memory. Physical document reading time, total application memory consumption and performance on diverse real-world documents were not measured.

A comparable pre-refactoring benchmark was unavailable; therefore, percentage performance improvement could not be calculated.

### 7.9 Conclusion

The performance testing results demonstrate that the Document Content Search & Retrieval System can efficiently process the tested document collections while returning the expected search results. The system demonstrates promising scalability and low additional memory allocation under the evaluated workloads.

## 8. Acceptance Testing

Twenty manual acceptance test cases are planned to verify document loading, searching, ranking, filtering, search history, error handling and application termination.

Passed: Pending

Failed: Pending

## 9. Functional Programming Verification

The application uses pure functions, higher-order functions, lambda expressions, function composition, immutable list updates, read-only configuration and reusable modules.

External operations such as file reading and console input/output are separated from the functional search core.

## 10. Conclusion

The implementation of the P1, P2 and P3 features has been prepared. Final software acceptance and release approval are subject to successful regression testing, performance evaluation and user acceptance testing.
