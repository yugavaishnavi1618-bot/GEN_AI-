def quick_sort(arr):
    iterations = 0

    def partition(low, high):
        nonlocal iterations
        pivot = arr[high]
        i = low - 1

        for j in range(low, high):
            iterations += 1
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

    stack = [(0, len(arr) - 1)]

    while stack:
        low, high = stack.pop()

        if low < high:
            p = partition(low, high)

            stack.append((low, p - 1))
            stack.append((p + 1, high))

    return iterations


arr = list(map(int, input("Enter array elements: ").split()))

print("Original Array:", arr)

count = quick_sort(arr)

print("Number of iterations:", count)
print("Sorted Array:", arr)
