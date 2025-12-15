def binary_search(arr, x):
    low = 0
    high = len(arr) - 1
    iterations = 0
    upper_bound = None

    while low <= high:
        iterations += 1
        mid = (low + high) // 2

        if arr[mid] >= x:
            upper_bound = arr[mid]
            high = mid - 1   # шукаємо меншу можливу верхню межу
        else:
            low = mid + 1

    return iterations, upper_bound

arr = [1.1, 2.3, 3.5, 4.8, 6.0, 7.2]

print(binary_search(arr, 4.0))
# (3, 4.8)

print(binary_search(arr, 3.5))
# (2, 3.5)

print(binary_search(arr, 8.0))
# (3, None)