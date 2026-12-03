# 교재
def srr_return(arr):
    n = len(arr)
    for i in range(0, n-1):
        min_idx = i
        for j in range(i+1, n):
            if arr[min_idx] > arr[j]:
                min_idx = j
        # temp = arr[i]
        # arr[i] = arr[min_idx]
        # arr[min_idx] = temp
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

test_arr = [5, 3, 8, 1, 4]
foo_index = srr_return(test_arr)
print(foo_index)

#

def insertion_sort(arr, data):
    find_index = -1
    for i in range(len(arr)):
        if arr[i] > data:
            find_index = i
            break
    if find_index == -1:
        return len(arr)
    else:
        return find_index

berfore_arr = [101, 202, 10 ,74, 155]
after_arr = []
print("Before sorting: ", berfore_arr)
for i in range(len(berfore_arr)):
    idx = insertion_sort(after_arr, berfore_arr[i])
    after_arr.insert(idx, berfore_arr[i])
print("After sorting: ", after_arr)

# 효율적인 삽입 정렬
def efficient_insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        for j in range(i, 0, -1):
            if arr[j] < arr[j-1]:
                arr[j], arr[j-1] = arr[j-1], arr[j]
    return arr

test_arr = [101, 202, 10 ,74, 155]
print("Before sorting: ", test_arr)