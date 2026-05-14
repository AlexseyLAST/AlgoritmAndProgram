import mmap
from testfile import TEST_FILE, create

create()

with open(TEST_FILE, "r+b") as f:          #бинарный режим
    mm = mmap.mmap(f.fileno(), 0)
    content = mm.read()
    print("Содержимое файла:")
    print(content.decode("utf-8"))
    mm.close()