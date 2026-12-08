def linear_search(arr, target):
    position = -1
    size = len(arr)
    for i in range(size):
        if arr[i] == target:
            position = i
            break
    print()
    return position
data = [1, 2, 3, 4, 5]
target_value = 3

target_value = input("Enter the target value to search: ")
position = linear_search(data, target_value)
if position != -1:
    print(f"Target value {target_value} found at index {position}.")
else:
    print(f"Target value {target_value} not found in the list.")