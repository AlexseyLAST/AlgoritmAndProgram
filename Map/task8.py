import mmap
from testfile import TEST_FILE, create

create()

with open(TEST_FILE, "r+b") as f:
    mm = mmap.mmap(f.fileno(), 0)
    mm.seek(0)

    error_count = 0

    while True:
        line = mm.readline()
        if not line:
            break
        if b"error" in line:               # проверяем байтовую подстроку
            error_count += 1
            print(f"  [НАЙДЕНО] {line.decode('utf-8').rstrip()}")

    print(f"\nСтрок с 'error': {error_count}")
    mm.close()