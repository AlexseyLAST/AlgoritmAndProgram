import mmap
from testfile import TEST_FILE, create

create()

with open(TEST_FILE, "r+b") as f:
    mm = mmap.mmap(f.fileno(), 0)

    word = b"data"
    count = 0
    pos = 0

    while True:
        pos = mm.find(word, pos)
        if pos == -1:
            break
        count += 1
        pos += len(word)

    print(f"Слово 'Na' встречается {count} раз")
    mm.close()