def find_min(arr):
    min_idx = 0
    for i in range(1, len(arr)):
        if arr[i] < arr[min_idx]:
            min_idx = i
    return min_idx

test_arr = [64, 25, 12, 22, 11]
foo_index = find_min(test_arr)
print(test_arr[foo_index])  # Output: 11, since 11 is the minimum value at index 4