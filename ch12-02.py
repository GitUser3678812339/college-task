def binary_search(arr, target):
    position = -1
    start = 0
    end = len(arr) - 1
    while start <= end:
        mid = (start + end) // 2
        if arr[mid] == target:
            return mid
        elif target > arr[mid]:
            start = mid + 1
        else:
            end = mid - 1
    return position

print("binary search example")
data = [10, 20, 30, 40, 50]
target_value = int(input("Enter the target value to search: "))
positionB = binary_search(data, target_value)
if positionB == -1:
    print(target_value, "not found in the array.")
else:
    print(target_value, "found at position", positionB)
