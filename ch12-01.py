def linear_search(arr, target):
    position1 = -1
    size = len(arr)
    for i in range(size):
        if arr[i] == target:
            position1 = i
            break
    print()
    return position1

data = [10, 20, 30, 40, 50]

target_value = int(input("Enter the target value to search: "))
print(data)
position = linear_search(data, target_value)
print(position)
if position == -1:
    print(target_value, "not found in the array.")
else:
    print(target_value, "found at index", position)

start = 0
end = 99 - 1
center = (start + end) // 2
print("start:", start, "end:", end, "center:", center)