def bubble_sort(values):
    arr = values[:]
    steps = []
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            steps.append({'array': arr[:], 'compare': [j, j + 1]})
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                steps.append({'array': arr[:], 'compare': [j, j + 1]})
        if not swapped:
            break
    steps.append({'array': arr[:], 'compare': []})
    return arr, steps


def selection_sort(values):
    arr = values[:]
    steps = []
    n = len(arr)
    for i in range(n):
        lowest = i
        for j in range(i + 1, n):
            steps.append({'array': arr[:], 'compare': [lowest, j]})
            if arr[j] < arr[lowest]:
                lowest = j
        if lowest != i:
            arr[i], arr[lowest] = arr[lowest], arr[i]
            steps.append({'array': arr[:], 'compare': [i, lowest]})
    steps.append({'array': arr[:], 'compare': []})
    return arr, steps


def insertion_sort(values):
    arr = values[:]
    steps = []
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            steps.append({'array': arr[:], 'compare': [j, j + 1]})
            arr[j + 1] = arr[j]
            j -= 1
            steps.append({'array': arr[:], 'compare': [j + 1]})
        arr[j + 1] = key
        steps.append({'array': arr[:], 'compare': [j + 1]})
    steps.append({'array': arr[:], 'compare': []})
    return arr, steps


def merge_sort(values):
    arr = values[:]
    steps = []

    def merge(lo, mid, hi):
        left = arr[lo:mid + 1]
        right = arr[mid + 1:hi + 1]
        i = j = 0
        k = lo
        while i < len(left) and j < len(right):
            steps.append({'array': arr[:], 'compare': [lo + i, mid + 1 + j]})
            if left[i] <= right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            steps.append({'array': arr[:], 'compare': [k]})
            k += 1
        while i < len(left):
            arr[k] = left[i]
            i += 1
            steps.append({'array': arr[:], 'compare': [k]})
            k += 1
        while j < len(right):
            arr[k] = right[j]
            j += 1
            steps.append({'array': arr[:], 'compare': [k]})
            k += 1

    def sort(lo, hi):
        if lo >= hi:
            return
        mid = (lo + hi) // 2
        sort(lo, mid)
        sort(mid + 1, hi)
        merge(lo, mid, hi)

    sort(0, len(arr) - 1)
    steps.append({'array': arr[:], 'compare': []})
    return arr, steps


def quick_sort(values):
    arr = values[:]
    steps = []

    def partition(lo, hi):
        pivot = arr[hi]
        i = lo - 1
        for j in range(lo, hi):
            steps.append({'array': arr[:], 'compare': [j, hi]})
            if arr[j] < pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                steps.append({'array': arr[:], 'compare': [i, j]})
        arr[i + 1], arr[hi] = arr[hi], arr[i + 1]
        steps.append({'array': arr[:], 'compare': [i + 1, hi]})
        return i + 1

    def sort(lo, hi):
        if lo < hi:
            p = partition(lo, hi)
            sort(lo, p - 1)
            sort(p + 1, hi)

    sort(0, len(arr) - 1)
    steps.append({'array': arr[:], 'compare': []})
    return arr, steps


ALGORITHMS = {
    'bubble': ('Bubble Sort', bubble_sort),
    'selection': ('Selection Sort', selection_sort),
    'insertion': ('Insertion Sort', insertion_sort),
    'merge': ('Merge Sort', merge_sort),
    'quick': ('Quick Sort', quick_sort),
}