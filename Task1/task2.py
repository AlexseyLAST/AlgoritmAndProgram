import time
import random


def find_duplicates_slow(arr):
    duplicates = set()
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):   # vlozen chikl
            if arr[i] == arr[j]:
                duplicates.add(arr[i])
    return duplicates


def find_duplicates_fast(arr):
    seen = set()
    duplicates = set()
    for num in arr:                         # 1
        if num in seen:                     # proverka
            duplicates.add(num)
        seen.add(num)
    return duplicates


def benchmark(size):
    print(f"\n{'='*45}")
    print(f"razmer spiska: {size:,} element")
    print(f"{'='*45}")

    arr = [random.randint(0, int(size * 0.7)) for _ in range(size)]

    start = time.perf_counter()
    result_slow = find_duplicates_slow(arr)
    slow_time = time.perf_counter() - start

    start = time.perf_counter()
    result_fast = find_duplicates_fast(arr)
    fast_time = time.perf_counter() - start

    correct = result_slow == result_fast

    print(f"O(n²) low : {slow_time:.4f} sec")
    print(f"O(n)  fast   : {fast_time:.6f} sec")
    print(f"over fast       : в {slow_time / max(fast_time, 0.000001):.0f} rwz")
    print(f"dubkicat. : {len(result_fast)} shtuk")
    print(f"result: {'da ✓' if correct else 'net ✗'}")



if __name__ == "__main__":
    benchmark(1_000)
    benchmark(5_000)
    benchmark(20_000)

    print(f"\n{'='*45}")
    print("big spisok (100 000) — tolko O(n):")
    arr_big = [random.randint(0, 70_000) for _ in range(100_000)]
    start = time.perf_counter()
    result = find_duplicates_fast(arr_big)
    t = time.perf_counter() - start
    print(f"O(n) vremya: {t:.4f} sec, dublicat: {len(result)}")