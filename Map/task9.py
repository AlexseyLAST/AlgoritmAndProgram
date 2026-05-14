import mmap
from testfile import TEST_FILE, create

create()

with open(TEST_FILE, "r+b") as f:
    mm = mmap.mmap(f.fileno(), 0)

    total = len(mm)
    mid   = total // 2                     # середина в байтах

    first_half  = mm[:mid]                 # bytes первой половины
    second_half = mm[mid:]                 # bytes второй половины

    print(f"Файл: {total} байт → делим на {mid} и {total - mid}")
    print(f"\n--- Первая половина ---\n{first_half.decode('utf-8')}")
    print(f"--- Вторая половина ---\n{second_half.decode('utf-8')}")

    mm.close()