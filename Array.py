def is_sorted(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True

nums = [10, 20, 30, 40, 50]

if is_sorted(nums):
    print("Array is sorted")
else:
    print("Array is not sorted")