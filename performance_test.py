
import time
import tracemalloc

from statistics import median

from search_engine import search_documents

from result_handler import rank_results

DOCUMENT_COUNTS = (10, 100, 500, 1000)

REPETITIONS = 5

SAMPLE_CONTENT = (
    "Python supports functional programming. "
    "Software development requires testing. "
    "Programmers write programs. "
    "Programming improves problem solving. "
) * 20

def generate_documents(count):

    return [
        {
            "filename": f"document_{index}.txt",
            "content": SAMPLE_CONTENT
        }

        for index in range(1, count + 1)
    ]

def execute_search(documents, query, mode):

    return rank_results(
        search_documents(
            documents, query, mode
        )
    )

def measure_performance(
    documents, query, mode
):

    execute_search(documents, query, mode)

    execution_times = []

    for _ in range(REPETITIONS):

        start_time = time.perf_counter()

        results = execute_search(
            documents, query, mode
        )

        end_time = time.perf_counter()

        execution_times.append(
            end_time - start_time
        )

    execution_time = median(execution_times)

    tracemalloc.start()

    try:

        execute_search(
            documents, query, mode
        )

        current_memory, peak_memory = (
            tracemalloc.get_traced_memory()
        )

    finally:

        tracemalloc.stop()

    total_occurrences = sum(
        map(
            lambda result: result["occurrences"],
            results
        )
    )

    return {
        "documents": len(documents),
        "mode": mode,
        "matches": len(results),
        "occurrences": total_occurrences,
        "time": execution_time,
        "memory": peak_memory / (1024 * 1024),
        "speed": (
            len(documents) / execution_time
            if execution_time > 0 else 0
        )
    }

def display_performance(result):

    print(
        f"{result['documents']:<10}"
        f"{result['mode']:<12}"
        f"{result['matches']:<10}"
        f"{result['occurrences']:<14}"
        f"{result['time']:<12.6f}"
        f"{result['memory']:<12.4f}"
        f"{result['speed']:<12.2f}"
    )

def main():

    search_cases = [
        ("Python", "keyword"),
        ("functional programming", "phrase"),
        ("Python AND Software", "and"),
        ("Python OR Java", "or"),
        ("program", "advanced")
    ]

    print("=" * 82)
    print("FINAL SYSTEM PERFORMANCE TEST")
    print("=" * 82)

    print(
        f"{'Documents':<10}"
        f"{'Mode':<12}"
        f"{'Matches':<10}"
        f"{'Occurrences':<14}"
        f"{'Time(s)':<12}"
        f"{'Memory(MB)':<12}"
        f"{'Docs/sec':<12}"
    )

    print("-" * 82)

    for count in DOCUMENT_COUNTS:

        documents = generate_documents(count)

        for query, mode in search_cases:

            result = measure_performance(
                documents, query, mode
            )

            display_performance(result)

        print("-" * 82)

    print("Performance testing completed.")

if __name__ == "__main__":

    main()