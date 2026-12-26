
# CAMPUSFIND - F7 PERFORMANCE COMPARISON

import time
import random
import statistics


# -------------------------------
# LINEAR SEARCH
# -------------------------------
def linear_search(data, target):

    comparisons = 0

    for item in data:
        comparisons += 1

        if item == target:
            return item, comparisons

    return None, comparisons


# -------------------------------
# HASH TABLE SEARCH
# -------------------------------
def hash_search(data, target):

    result = data.get(target)

    # One dictionary lookup operation.
    # Internal hash-table comparisons are handled by Python.
    comparisons = 1

    return result, comparisons


# -------------------------------
# BUBBLE SORT
# -------------------------------
def bubble_sort(data):

    arr = data.copy()
    n = len(arr)
    comparisons = 0

    for i in range(n):

        swapped = False

        for j in range(0, n - i - 1):

            comparisons += 1

            if arr[j] > arr[j + 1]:

                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr, comparisons


# -------------------------------
# INSERTION SORT
# -------------------------------
def insertion_sort(data):

    arr = data.copy()
    comparisons = 0

    for i in range(1, len(arr)):

        key = arr[i]
        j = i - 1

        while j >= 0:

            comparisons += 1

            if arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break

        arr[j + 1] = key

    return arr, comparisons


# -------------------------------
# MEASURE EXECUTION TIME
# -------------------------------
def measure_time(function, *args):

    times = []

    for _ in range(5):

        start = time.perf_counter()

        function(*args)

        end = time.perf_counter()

        times.append((end - start) * 1000)

    return statistics.median(times)


# -------------------------------
# PERFORMANCE TEST
# -------------------------------
def run_performance_test():

    print("\n==========================================")
    print(" CAMPUSFIND - F7 PERFORMANCE ANALYSIS")
    print("==========================================")

    sizes = [50, 100, 500]

    random.seed(42)

    for size in sizes:

        print("\n------------------------------------------")
        print("DATASET SIZE:", size)
        print("------------------------------------------")

        data = list(range(size))
        random.shuffle(data)

        target = data[-1]

        hash_data = {item: item for item in data}

        # SEARCH TESTS
        linear_time = measure_time(
            linear_search, data, target
        )

        hash_time = measure_time(
            hash_search, hash_data, target
        )

        linear_result, linear_comparisons = linear_search(
            data, target
        )

        hash_result, hash_comparisons = hash_search(
            hash_data, target
        )

        # SORTING TESTS
        bubble_time = measure_time(
            bubble_sort, data
        )

        insertion_time = measure_time(
            insertion_sort, data
        )

        bubble_result, bubble_comparisons = bubble_sort(data)

        insertion_result, insertion_comparisons = insertion_sort(data)

        # DISPLAY SEARCH RESULTS
        print("\nSEARCH ALGORITHMS")

        print("Linear Search:")
        print("Execution Time:", round(linear_time, 5), "ms")
        print("Comparisons:", linear_comparisons)

        print("\nHash Table Search:")
        print("Execution Time:", round(hash_time, 5), "ms")
        print("Lookup Operations:", hash_comparisons)

        # DISPLAY SORTING RESULTS
        print("\nSORTING ALGORITHMS")

        print("Bubble Sort:")
        print("Execution Time:", round(bubble_time, 5), "ms")
        print("Comparisons:", bubble_comparisons)

        print("\nInsertion Sort:")
        print("Execution Time:", round(insertion_time, 5), "ms")
        print("Comparisons:", insertion_comparisons)

        # VERIFY RESULTS
        print("\nRESULT VERIFICATION")

        print("Linear Search:", "PASS" if linear_result == target else "FAIL")
        print("Hash Search:", "PASS" if hash_result == target else "FAIL")
        print("Bubble Sort:", "PASS" if bubble_result == sorted(data) else "FAIL")
        print("Insertion Sort:", "PASS" if insertion_result == sorted(data) else "FAIL")

    print("\n==========================================")
    print("F7 PERFORMANCE TEST COMPLETED!")
    print("==========================================")


if __name__ == "__main__":
    run_performance_test()
