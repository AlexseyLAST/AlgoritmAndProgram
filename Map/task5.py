import mmap
from testfile import TEST_FILE, create

create()

with open(TEST_FILE, "r+b") as f:
    mm = mmap.mmap(f.fileno(), 0)
    mm.seek(0)

    line_num = 1
    while True:
        line = mm.readline()
        if not line:
            break
        print(f"Строка {line_num:2d}: {line.decode('utf-8').rstrip()}")
        line_num += 1

    mm.close()