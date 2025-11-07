def find_max_manual(arr):
    arr = [3, 1, 4, 1, 5, 9, 2, 6]
    if not arr:
        return None
    max_num = arr[0]
    for num in arr:
        if num > max_num:
            max_num = num
    return max_num

print(find_max_manual(arr))  # Output: 9