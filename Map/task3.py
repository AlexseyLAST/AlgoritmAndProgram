import mmap
from testfile import TEST_FILE, create

create()

with open(TEST_FILE, "r+b") as f:
    mm = mmap.mmap(f.fileno(), 0)
    result = mm.find(b"Na") != -1      # -1 = не найдено → False
    print(f"Слово 'na' найдено: {result}")
    mm.close()