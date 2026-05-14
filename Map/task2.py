
import mmap
from testfile import TEST_FILE, create

create()

with open(TEST_FILE, "r+b") as f:
    mm = mmap.mmap(f.fileno(), 0)
    count = len(mm)
    print(f"Количество символов в файле: {count}")
    mm.close()