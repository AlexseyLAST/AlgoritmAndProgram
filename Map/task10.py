import mmap
from testfile import TEST_FILE, create

create()

with open(TEST_FILE, "r+b") as f:
    mm = mmap.mmap(f.fileno(), 0)

    word      = b"id"
    positions = []
    pos       = 0

    while True:
        pos = mm.find(word, pos)
        if pos == -1:
            break
        positions.append(pos)              # сохраняем позицию
        pos += len(word)                   # сдвигаемся дальше

    print(f"Все позиции слова 'id': {positions}")
    print(f"Всего вхождений: {len(positions)}")

    mm.close()