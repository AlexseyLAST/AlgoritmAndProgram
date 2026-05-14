import random
from collections import Counter


def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quicksort(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1

    if low < high:
        pi = partition(arr, low, high)
        quicksort(arr, low, pi - 1)
        quicksort(arr, pi + 1, high)


def quickselect(arr, low, high, k):
    if low == high:
        return arr[low]

    pi = partition(arr, low, high)

    rank = high - pi + 1

    if k == rank:
        return arr[pi]
    elif k < rank:
        return quickselect(arr, pi + 1, high, k)
    else:
        return quickselect(arr, low, pi - 1, k - rank)


def kth_largest(arr, k):
    a = arr[:]
    return quickselect(a, 0, len(a) - 1, k)




def partition_count(arr, low, high, counter):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            counter[0] += 1

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    counter[0] += 1
    return i + 1


def quicksort_count(arr, low=0, high=None, counter=None):
    if counter is None:
        counter = [0]
    if high is None:
        high = len(arr) - 1

    if low < high:
        pi = partition_count(arr, low, high, counter)
        quicksort_count(arr, low, pi - 1, counter)
        quicksort_count(arr, pi + 1, high, counter)

    return counter[0]




def sort_even_odd(arr):
    evens = sorted(x for x in arr if x % 2 == 0)
    odds  = sorted(x for x in arr if x % 2 != 0)
    return evens + odds



def partition_random(arr, low, high):
    rand_idx = random.randint(low, high)
    arr[rand_idx], arr[high] = arr[high], arr[rand_idx]
    return partition(arr, low, high)


def quicksort_random(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1

    if low < high:
        pi = partition_random(arr, low, high)
        quicksort_random(arr, low, pi - 1)
        quicksort_random(arr, pi + 1, high)




def partition_three_way(arr, low, high):

    pivot = arr[low]
    lt = low
    gt = high
    i  = low

    while i <= gt:
        if arr[i] < pivot:
            arr[lt], arr[i] = arr[i], arr[lt]
            lt += 1
            i  += 1
        elif arr[i] > pivot:
            arr[i], arr[gt] = arr[gt], arr[i]
            gt -= 1
        else:
            i += 1

    return lt, gt


def quicksort_3way(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1

    if low < high:
        lt, gt = partition_three_way(arr, low, high)
        quicksort_3way(arr, low, lt - 1)
        quicksort_3way(arr, gt + 1, high)



def top_k_frequent(arr, k):
    freq = Counter(arr)
    freqs = list(freq.values())

    threshold = kth_largest(freqs, k)

    result = []
    for elem, count in sorted(freq.items(), key=lambda x: -x[1]):
        if len(result) < k:
            result.append(elem)

    return result



def quicksort_iterative(arr):

    low, high = 0, len(arr) - 1
    stack = [(low, high)]

    while stack:
        low, high = stack.pop()

        if low < high:
            pi = partition(arr, low, high)

            stack.append((low, pi - 1))
            stack.append((pi + 1, high))




def run_tests():
    sep = "─" * 48

    print(sep)
    print("1")
    arr = [5, 3, 8, 4, 2, 7, 1, 10]
    quicksort(arr)
    print(f"  Результат : {arr}")
    print(f"  Ожидалось : [1, 2, 3, 4, 5, 7, 8, 10]")
    assert arr == [1, 2, 3, 4, 5, 7, 8, 10], "ОШИБКА"



    print(sep)
    print("2")
    arr = [7, 10, 4, 3, 20, 15]
    result = kth_largest(arr, 3)
    print(f"  arr = {arr}")
    print(f"  k=1 → {kth_largest(arr, 1)}  (наибольший)")
    print(f"  k=3 → {result}   (3-й по величине)")
    print(f"  k=6 → {kth_largest(arr, 6)}   (наименьший)")
    assert result == 10, "ОШИБКА"


    print(sep)
    print("3")
    arr = [4, 2, 6, 1]
    a = arr[:]
    swaps = quicksort_count(a)
    print(f"  arr до  : {arr}")
    print(f"  arr после: {a}")
    print(f"  Swap'ов : {swaps}")
    assert a == sorted(arr), "ОШИБКА"

    print(sep)
    print("4")
    arr = [5, 2, 9, 1, 6, 4]
    result = sort_even_odd(arr)
    print(f"  Вход     : {arr}")
    print(f"  Результат: {result}")
    print(f"  Ожидалось: [2, 4, 6, 1, 5, 9]")
    assert result == [2, 4, 6, 1, 5, 9], "ОШИБКА"

    print(sep)
    print("5")
    arr = [5, 3, 8, 4, 2, 7, 1, 10]
    quicksort_random(arr)
    print(f"  Результат : {arr}")
    assert arr == sorted([5, 3, 8, 4, 2, 7, 1, 10]), "ОШИБКА"

    already_sorted = list(range(1, 21))
    quicksort_random(already_sorted)
    print(f"  Уже отсортированный (20 эл.) → {already_sorted}")


    print(sep)
    print("6")
    arr = [3, 5, 2, 3, 3, 1, 4]
    quicksort_3way(arr)
    print(f"  Результат : {arr}")
    print(f"  Ожидалось : [1, 2, 3, 3, 3, 4, 5]")
    assert arr == [1, 2, 3, 3, 3, 4, 5], "ОШИБКА"

    arr2 = [1, 1, 1, 1, 1]
    quicksort_3way(arr2)
    print(f"  Все одинаковые: {arr2}")

    print(sep)
    print(" 7")
    arr = [1, 1, 1, 2, 2, 3]
    result = top_k_frequent(arr, 2)
    print(f"  arr = {arr}, k = 2")
    print(f"  Результат : {result}")
    print(f"  Ожидалось : [1, 2]")
    assert set(result) == {1, 2}

    print(sep)
    print(" 8")
    arr = [5, 3, 8, 4, 2, 7, 1, 10]
    quicksort_iterative(arr)
    print(f"  Результат : {arr}")
    print(f"  Ожидалось : [1, 2, 3, 4, 5, 7, 8, 10]")
    assert arr == [1, 2, 3, 4, 5, 7, 8, 10]

    print(sep)


if __name__ == "__main__":
    run_tests()