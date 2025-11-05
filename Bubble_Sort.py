def bubble_sort(arr):
    """
    Perform Bubble Sort on the given list.
     :param arr: List of numbers to sort
     :return: Sorted list
     """

    n = len(arr)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]



if __name__ == "__main__":
    nums = [64, 34, 25, 12, 22, 11, 90]
    print("Unsorted list:", nums)
    bubble_sort(nums)
    print("Sorted list:", nums)
