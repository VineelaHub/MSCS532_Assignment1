def insertion_sort_descending(arr):
    """
    Sorts the array in monotonically decreasing order
    using the Insertion Sort algorithm.
    """
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        # Move elements smaller than key one position ahead
        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key


if __name__ == "__main__":
    data = [5, 2, 9, 1, 5, 6]
    print("Original array:", data)
    insertion_sort_descending(data)
    print("Sorted array (descending):", data)
