
import mmap
from testfile import TEST_FILE, create

create()

with open(TEST_FILE, "r+b") as f:
    mm = mmap.mmap(f.fileno(), 0)

    pos = mm.find(b"cat")
    if pos != -1:
        mm[pos:pos + 3] = b"dog"
        print(f"'cat' на позиции {pos} заменён на 'dog'")
    else:
        print("'cat' не найден")

    mm.flush()
    mm.close()


with open(TEST_FILE, "r", encoding="utf-8") as f:
    for i, line in enumerate(f, 1):
        if "dog" in line or "cat" in line:
            print(f"→ Строка {i}: {line.rstrip()}")