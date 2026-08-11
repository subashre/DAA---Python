import random
import time


def interpolation_search(arr, target):
    low = 0
    high = len(arr) - 1
    comparisons = 0

    while low <= high and arr[low] <= target <= arr[high]:
        comparisons += 1

        if low == high:
            if arr[low] == target:
                return low, comparisons
            return -1, comparisons

        if arr[high] == arr[low]:
            break

        pos = low + int(
            ((target - arr[low]) * (high - low))
            / (arr[high] - arr[low])
        )

        if arr[pos] == target:
            return pos, comparisons

        elif arr[pos] < target:
            low = pos + 1

        else:
            high = pos - 1

    return -1, comparisons


def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    comparisons = 0

    while low <= high:
        comparisons += 1
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid, comparisons

        elif arr[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1, comparisons


# Main
arr = [2, 5, 10, 15, 23, 35, 48, 60, 75, 90, 105, 120]
target = 35

idx, comps = interpolation_search(arr, target)

print("Array:", arr)
print("Searching for:", target)
print("Found at index:", idx)
print("Comparisons:", comps)

print("\nPerformance Analysis")
print("-" * 60)
print(f"{'Size':>10} {'IS Time(ms)':>15} {'BS Time(ms)':>15}")

for size in [1000, 5000, 10000, 50000, 100000]:

    arr = sorted(random.sample(range(size * 10), size))
    target = arr[random.randint(0, size - 1)]

    start = time.perf_counter()
    for _ in range(100):
        interpolation_search(arr, target)
    is_time = (time.perf_counter() - start) / 100 * 1000

    start = time.perf_counter()
    for _ in range(100):
        binary_search(arr, target)
    bs_time = (time.perf_counter() - start) / 100 * 1000

    print(f"{size:>10} {is_time:>15.4f} {bs_time:>15.4f}")