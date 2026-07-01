import time
import random


def interpolation_search(arr, target):
    """
    Interpolation Search Algorithm
    Time Complexity:
        Average Case  -> O(log log n)
        Worst Case    -> O(n)

    Space Complexity -> O(1)
    """

    low = 0
    high = len(arr) - 1
    comparisons = 0

    while low <= high and arr[low] <= target <= arr[high]:

        comparisons += 1

        # Avoid division by zero
        if arr[high] == arr[low]:
            if arr[low] == target:
                return low, comparisons
            return -1, comparisons

        # Estimate position
        pos = low + int(
            ((target - arr[low]) * (high - low))
            / (arr[high] - arr[low])
        )

        # Target found
        if arr[pos] == target:
            return pos, comparisons

        # Target is on right side
        elif arr[pos] < target:
            low = pos + 1

        # Target is on left side
        else:
            high = pos - 1

    return -1, comparisons


# Main Program
arr = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
target = 70

start_time = time.time()

idx, comps = interpolation_search(arr, target)

end_time = time.time()

print("Array:", arr)
print("Searching for:", target)

if idx != -1:
    print(f"Element found at index: {idx}")
else:
    print("Element not found")

print("Comparisons:", comps)
print("Execution Time:", end_time - start_time, "seconds")

    
