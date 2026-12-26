
# CAMPUSFIND - F3 SORTING ALGORITHMS

# BUBBLE SORT
def bubble_sort(items, key="date", reverse=False):

    arr = [item.copy() for item in items]

    n = len(arr)

    for i in range(n):

        swapped = False

        for j in range(0, n - i - 1):

            first = str(arr[j].get(key, "")).casefold()
            second = str(arr[j + 1].get(key, "")).casefold()

            if (first > second and not reverse) or \
               (first < second and reverse):

                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


# INSERTION SORT
def insertion_sort(items, key="date", reverse=False):

    arr = [item.copy() for item in items]

    for i in range(1, len(arr)):

        current = arr[i]
        current_value = str(
            current.get(key, "")
        ).casefold()

        j = i - 1

        while j >= 0:

            previous_value = str(
                arr[j].get(key, "")
            ).casefold()

            should_shift = (
                previous_value < current_value
                if reverse
                else previous_value > current_value
            )

            if should_shift:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break

        arr[j + 1] = current

    return arr
