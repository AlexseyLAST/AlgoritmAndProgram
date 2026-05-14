def func_a(n): #2 нкзавис цикла
    print(f"\n[ a ] n = {n}")
    for i in range(n):          #0 до н цисла
        print(f"  1: {i}")
    for i in range(n, -1, -1):  # н до 0 цисла
        print(f"  2: {i}")    #2 последовательного цикла 2н это и есть 0(н)

def func_b(n): # деление на 2
    print(f"\n[ b] n = {n}")
    i = n
    steps = 0
    while i >= 1:
        print(f"  i = {i}")
        i = i // 2
        steps += 1
    print(f" : {steps}  (log2({n}) ≈ {n.bit_length() - 1})") #i делится раз за зароом на два


def func_v(n): #цикл с константой
    print(f"\n[ b] n = {n}")
    total = 0
    for i in range(n):
        for j in range(10):     # vsegda 10
            total += 1
    print(f" {total}  (: {n * 10})") #10 n operachiy 10 konstant



if __name__ == "__main__":
    func_a(3)
    func_b(16)
    func_v(4)

    print("\n" + "="*40)