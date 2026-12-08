def bubble_sort(arr):
    n = len(arr)
    for end in range(n-1, 0 , -1):
        for cur in range(0, end):
            if arr[cur] > arr[cur+1]:
                arr[cur], arr[cur+1] = arr[cur+1], arr[cur]
    return arr

data = [5, 3, 8, 1, 4]
sorted_data = bubble_sort(data)
print("Sorted array:", sorted_data)


def quick_sort2(arr):
    n = len(arr)
    if n <= 1:
        return arr
    pivot = arr[n // 2]
    if n <= 1:
        return arr
    pivot = arr[n // 2]
    left, right = [], []
    for num in arr:
        if num < pivot:
            left.append(num)
        elif num > pivot:
            right.append(num)
    return quick_sort2(left) + [pivot] + quick_sort2(right)

data2 = [145, 120, 10, 74, 155]
sorted_data2 = quick_sort2(data2)
print("Sorted array:", sorted_data2)