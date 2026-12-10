
from time import perf_counter

from search_engine import search_documents

from result_handler import calculate_total_matches


def generate_documents(number):

    return [
        {
            "filename": f"document_{i + 1}.txt",
            "content": (
                "Python supports functional programming. "
                "Python is useful. "
            ) * 100
        }

        for i in range(number)
    ]


def measure_performance(number):

    documents = generate_documents(number)

    start_time = perf_counter()

    results = search_documents(
        documents, "Python"
    )

    end_time = perf_counter()

    execution_time = end_time - start_time

    print("\nDocuments searched:", number)

    print("Matching documents:", len(results))

    print(
        "Total occurrences:",
        calculate_total_matches(results)
    )

    print(
        f"Execution time: {execution_time:.6f} seconds"
    )


def main():

    print("=" * 50)
    print("PERFORMANCE TESTING")
    print("=" * 50)

    for number in (10, 100, 500, 1000):

        measure_performance(number)


if __name__ == "__main__":
    main()
