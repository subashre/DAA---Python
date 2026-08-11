comparison_count = 0


def min_max_dc(arr, low, high):

    global comparison_count

    # One element
    if low == high:
        return arr[low], arr[low]

    # Two elements
    if high == low + 1:

        comparison_count += 1

        if arr[low] < arr[high]:
            return arr[low], arr[high]

        return arr[high], arr[low]

    # Divide
    mid = (low + high) // 2

    lmin, lmax = min_max_dc(arr, low, mid)
    rmin, rmax = min_max_dc(arr, mid + 1, high)

    # Combine
    comparison_count += 1
    overall_min = min(lmin, rmin)

    comparison_count += 1
    overall_max = max(lmax, rmax)

    return overall_min, overall_max


def min_max_naive(arr):

    mn = arr[0]
    mx = arr[0]

    comparisons = 0

    for x in arr[1:]:

        comparisons += 1

        if x < mn:
            mn = x

        comparisons += 1

        if x > mx:
            mx = x

    return mn, mx, comparisons


# Main
arr = [3, 1, 7, 4, 9, 2, 8, 5, 6, 0]

comparison_count = 0

mn, mx = min_max_dc(arr, 0, len(arr) - 1)

dc_comps = comparison_count

_, _, naive_comps = min_max_naive(arr)

print("Array:", arr)
print("Minimum:", mn)
print("Maximum:", mx)

print("D&C Comparisons:", dc_comps)
print("Naive Comparisons:", naive_comps)