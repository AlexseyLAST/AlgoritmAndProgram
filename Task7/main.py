import threading
import time
import random

# ============================================================
# Задача 1: Двойной барьер — два этапа синхронизации
# ============================================================
print("=" * 50)
print("Задача 1: Двойной барьер")
print("=" * 50)

def worker_task1(barrier, name):
    print(f"{name}: часть 1 выполнена")
    barrier.wait()                      # первый барьер — ждём всех после части 1
    print(f"{name}: часть 2 выполнена")
    barrier.wait()                      # второй барьер — ждём всех после части 2
    print(f"{name}: завершился")

barrier1 = threading.Barrier(3)

threads = [threading.Thread(target=worker_task1, args=(barrier1, f"T{i}")) for i in range(3)]
for t in threads: t.start()
for t in threads: t.join()

# ============================================================
# Задача 2: Главный поток после барьера
# ============================================================
print("\n" + "=" * 50)
print("Задача 2: Главный поток после барьера")
print("=" * 50)

# barrier.wait() возвращает 0 ровно одному потоку (последнему, кто пришёл).
# Этот поток становится «главным» и выполняет дополнительное действие.

def worker_task2(barrier, name):
    print(f"{name}: считает результат...")
    time.sleep(0.5)

    index = barrier.wait()              # каждый поток получает свой индекс
    if index == 0:                      # только один поток получает 0
        print(">>> Общий результат посчитан <<<")

    print(f"{name}: продолжает работу")

barrier2 = threading.Barrier(3)

threads = [threading.Thread(target=worker_task2, args=(barrier2, f"T{i}")) for i in range(3)]
for t in threads: t.start()
for t in threads: t.join()

# ============================================================
# Задача 3: Неравное количество потоков — ошибка и timeout
# ============================================================
print("\n" + "=" * 50)
print("Задача 3: Барьер на 4, потоков 3 (timeout = 2 сек)")
print("=" * 50)

# Проблема: барьер ждёт 4 потока, но их только 3.
# Без timeout потоки заблокируются навсегда.
# Решение: передать timeout в barrier.wait(timeout=N).
# Если за N секунд барьер не собрал нужное число потоков →
# выбрасывается threading.BrokenBarrierError.

def worker_task3(barrier, name):
    print(f"{name}: дошёл до барьера")
    try:
        barrier.wait(timeout=2)         # ждём максимум 2 секунды
        print(f"{name}: прошёл барьер")
    except threading.BrokenBarrierError:
        print(f"{name}: timeout! Барьер сломан — не хватило потоков")

barrier3 = threading.Barrier(4)        # ожидает 4 потока, но запустим 3

threads = [threading.Thread(target=worker_task3, args=(barrier3, f"T{i}")) for i in range(3)]
for t in threads: t.start()
for t in threads: t.join()

# ============================================================
# Задача 4: Имитация этапов обработки данных
# ============================================================
print("\n" + "=" * 50)
print("Задача 4: Этапы обработки данных")
print("=" * 50)

# Все три этапа (загрузка → обработка → сохранение) выполняются
# строго синхронно: следующий этап начинается только когда
# все потоки завершили предыдущий.

def worker_task4(barrier, name):
    # Этап 1: загрузка
    time.sleep(random.uniform(0.3, 0.8))
    print(f"{name}: данные загружены")
    barrier.wait()

    # Этап 2: обработка
    time.sleep(random.uniform(0.3, 0.8))
    print(f"{name}: данные обработаны")
    barrier.wait()

    # Этап 3: сохранение
    time.sleep(random.uniform(0.3, 0.8))
    print(f"{name}: результат сохранён")

barrier4 = threading.Barrier(3)

threads = [threading.Thread(target=worker_task4, args=(barrier4, f"T{i}")) for i in range(3)]
for t in threads: t.start()
for t in threads: t.join()

# ============================================================
# Задача 5: Случайное время + проверка синхронности
# ============================================================
print("\n" + "=" * 50)
print("Задача 5: Случайное время + проверка по времени")
print("=" * 50)

# До барьера каждый поток заканчивает в разное время (хаотично).
# После барьера все стартуют одновременно — разница во времени
# между потоками будет минимальной (< 0.01 сек).

def worker_task5(barrier, name):
    delay = random.randint(1, 5)
    time.sleep(delay)
    print(f"{name}: закончил этап 1 (задержка {delay}с) | время: {time.time():.3f}")

    barrier.wait()

    # После барьера — все стартуют вместе
    print(f"{name}: начал этап 2 | время: {time.time():.3f}")

barrier5 = threading.Barrier(3)

threads = [threading.Thread(target=worker_task5, args=(barrier5, f"T{i}")) for i in range(3)]
for t in threads: t.start()
for t in threads: t.join()

# ============================================================
# Задача 6 (Бонус): Барьер в цикле
# ============================================================
print("\n" + "=" * 50)
print("Задача 6 (Бонус): Барьер в цикле")
print("=" * 50)

# На каждой итерации все потоки синхронизируются — никто не
# уходит на следующую итерацию, пока все не завершили текущую.
# threading.Barrier автоматически сбрасывается после каждого
# срабатывания, поэтому один и тот же объект работает в цикле.

def worker_task6(barrier, name):
    for i in range(3):
        delay = random.uniform(0.2, 0.7)
        time.sleep(delay)
        print(f"{name}: итерация {i} завершена")
        barrier.wait()              # синхронизация на каждой итерации
        print(f"{name}: итерация {i} — все готовы, идём дальше")

barrier6 = threading.Barrier(3)

threads = [threading.Thread(target=worker_task6, args=(barrier6, f"T{i}")) for i in range(3)]
for t in threads: t.start()
for t in threads: t.join()

print("\nВсе задачи выполнены!")