import random
import time
import statistics
import matplotlib.pyplot as plt


# Сортировка Шелла
def shell_sort(some_list):
    n = len(some_list)
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            temp = some_list[i]
            j = i

            while j >= gap and some_list[j - gap] > temp:
                some_list[j] = some_list[j - gap]
                j -= gap

            some_list[j] = temp

        gap //= 2

    return some_list


# a. Список случайных чисел
def generate_random(n):
    return [random.randint(0, n * 10) for _ in range(n)]


# b. Список, отсортированный в обратном порядке
def generate_reverse(n):
    return list(range(n, 0, -1))


# c. Почти отсортированный список:
# один элемент в середине находится не на своем месте
def generate_almost_sorted(n):
    arr = list(range(n))

    if n > 1:
        middle = n // 2
        value = arr.pop(middle)
        arr.insert(n - 1, value)

    return arr


# d. Половина данных равна 0,
# половина оставшихся равна 1 и так далее
def generate_groups(n):
    arr = []
    remaining = n
    value = 0

    while remaining > 0:
        count = max(1, remaining // 2)
        arr.extend([value] * count)
        remaining -= count
        value += 1

    return arr


# e. Первые 5% случайные,
# оставшиеся 95% упорядочены
def generate_five_percent_random(n):
    k = max(1, int(n * 0.05))

    first = [
        random.randint(0, n * 2)
        for _ in range(k)
    ]

    last = list(range(k, n))

    return first + last


# f. Все элементы находятся в пределах
# 10 позиций от своего окончательного места
def generate_near_sorted(n):
    arr = list(range(n))

    for start in range(0, n, 10):
        block = arr[start:start + 10]
        random.shuffle(block)
        arr[start:start + 10] = block

    return arr


# Размеры массивов
n_values = [100, 500, 1000, 2000, 4000, 6000, 8000, 10000]


# Все варианты входных данных
generators = {
    "a. Случайные числа": generate_random,
    "b. Обратный порядок": generate_reverse,
    "c. Почти отсортированный": generate_almost_sorted,
    "d. Группы одинаковых чисел": generate_groups,
    "e. 5% случайных элементов": generate_five_percent_random,
    "f. В пределах 10 позиций": generate_near_sorted
}


results = {}


print("Начало экспериментов\n")


# Измерение времени сортировки
for name, generator in generators.items():

    times = []

    print(name)

    for n in n_values:

        measurements = []

        # Пять измерений для каждого размера массива
        for _ in range(5):

            arr = generator(n)

            start = time.perf_counter()
            sorted_arr = shell_sort(arr)
            end = time.perf_counter()

            if sorted_arr != sorted(sorted_arr):
                print("Ошибка сортировки!")

            measurements.append(end - start)

        average_time = statistics.mean(measurements)
        times.append(average_time)

        print(f"Размер массива: {n}, "
              f"время: {average_time:.6f} сек")

    results[name] = times

    print()


# Построение и сохранение шести графиков
for name, times in results.items():

    plt.figure(figsize=(8, 5))

    plt.plot(n_values, times, marker='o')

    plt.title(name)
    plt.xlabel("Размер массива n")
    plt.ylabel("Время выполнения (сек)")

    plt.grid(True)

    plt.tight_layout()

    filename = name.split(". ")[0] + "_graph.png"
    plt.savefig(filename)

    plt.show()


print("Все эксперименты завершены!")