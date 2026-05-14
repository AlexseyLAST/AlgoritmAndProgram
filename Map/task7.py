import mmap
from testfile import TEST_FILE, create

create()

with open(TEST_FILE, "r+b") as f:
    mm = mmap.mmap(f.fileno(), 0)
    mm.seek(0)

    longest = b""

    while True:
        line = mm.readline()
        if not line:
            break
        if len(line) > len(longest):
            longest = line

    print(f"Самая длинная строка ({len(longest)} байт):")
    print(f"  {longest.decode('utf-8').rstrip()}")
    mm.close()