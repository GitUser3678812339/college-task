def find_min(arr):
    min_idx = 0
    after_arr = []
    for i in range(1, len(arr)):
        if arr[min_idx] > arr[i]:
            min_idx = i
    after_arr.append(arr[min_idx])
    return after_arr

test_arr = [5, 3, 8, 1, 4]
# test_arr = [55, 88, 33, 77]
# foo_index = find_min(test_arr)
# print("The index of the minimum value is: ", str(foo_index) + ", value = " + str(test_arr[foo_index]))


foo_index = find_min(test_arr)
print("Sorted array: ", foo_index)