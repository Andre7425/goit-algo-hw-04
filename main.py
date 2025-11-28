import timeit
import random

# --- Реалізація алгоритмів ---

def insertion_sort(lst):
    """Сортування вставками (Insertion Sort). O(N^2)"""
    for i in range(1, len(lst)):
        key = lst[i]
        j = i - 1
        while j >= 0 and key < lst[j]:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = key
    return lst

def merge_sort(arr):
    """Сортування злиттям (Merge Sort). O(N log N)"""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    return merge(merge_sort(left_half), merge_sort(right_half))

def merge(left, right):
    merged = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged

# --- Функція тестування ---

def measure_time(sort_function, data):
    """
    Вимірює час виконання функції сортування.
    Ми передаємо data.copy(), щоб кожне сортування працювало з чистим масивом,
    а не з уже відсортованим попереднім тестом.
    """
    return timeit.timeit(lambda: sort_function(data.copy()), number=1)

def main():
    # Набори розмірів масивів для тестування
    # 100 - маленький, 1000 - середній, 10000 - великий
    # (Більше 10000 Insertion Sort буде обробляти дуже довго)
    sizes = [100, 1000, 5000, 10000]
    
    print(f"{'Algorithm':<20} | {'Size':<10} | {'Time (sec)':<15}")
    print("-" * 50)

    for size in sizes:
        # Генерація випадкового масиву
        test_data = [random.randint(0, 100000) for _ in range(size)]

        # 1. Insertion Sort
        # На великих масивах Insertion Sort може бути дуже повільним,
        # тому для 10000 можна побачити значну затримку.
        t_insert = measure_time(insertion_sort, test_data)
        print(f"{'Insertion Sort':<20} | {size:<10} | {t_insert:.6f}")

        # 2. Merge Sort
        t_merge = measure_time(merge_sort, test_data)
        print(f"{'Merge Sort':<20} | {size:<10} | {t_merge:.6f}")

        # 3. Timsort (Python Built-in)
        # Використовуємо sorted(), яка реалізує Timsort
        t_timsort = measure_time(sorted, test_data)
        print(f"{'Timsort (Built-in)':<20} | {size:<10} | {t_timsort:.6f}")
        
        print("-" * 50)

if __name__ == "__main__":
    main()