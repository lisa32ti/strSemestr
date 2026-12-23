def shell_sort(some_list):
    gaps = [7, 5, 3, 1]
    total_comparisons = 0

    for gap in gaps:
        comparisons = 0

        for i in range(gap, len(some_list)):
            temp = some_list[i]
            j = i

            while j >= gap:
                comparisons += 1

                if some_list[j - gap] > temp:
                    some_list[j] = some_list[j - gap]
                    j -= gap
                else:
                    break

            some_list[j] = temp

        total_comparisons += comparisons

        print(f"\nШаг {gap}:")
        print(some_list)
        print(f"Количество сравнений: {comparisons}")

    print(f"\nВсего сравнений: {total_comparisons}")

    return some_list


numbers = [
    16, 15, 14, 13, 12, 11, 10, 9,
    8, 7, 6, 5, 4, 3, 2, 1
]

print("Исходный список:")
print(numbers)

print("\nРезультаты сортировки:")

shell_sort(numbers)

print("\nИтоговый отсортированный список:")
print(numbers)
