def merge(left, right):
    """
    Допоміжна функція, яка об'єднує два відсортовані списки в один.
    Це класична частина алгоритму Merge Sort.
    """
    merged = []
    i = 0
    j = 0
    
    # Порівнюємо елементи і додаємо менший до результату
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    
    # Додаємо залишки (якщо один зі списків закінчився раніше)
    merged.extend(left[i:])
    merged.extend(right[j:])
    
    return merged

def merge_k_lists(lists):
    """
    Функція для об'єднання k відсортованих списків.
    Використовує рекурсивний підхід (Divide & Conquer), схожий на Merge Sort.
    """
    # Базові випадки
    if not lists:
        return []
    if len(lists) == 1:
        return lists[0]
    
    # Знаходимо середину списку списків
    mid = len(lists) // 2
    
    # Рекурсивно об'єднуємо ліву половину списків
    left_part = merge_k_lists(lists[:mid])
    
    # Рекурсивно об'єднуємо праву половину списків
    right_part = merge_k_lists(lists[mid:])
    
    # Об'єднуємо два отримані великі списки
    return merge(left_part, right_part)

if __name__ == "__main__":
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged_list = merge_k_lists(lists)
    print("Відсортований список:", merged_list)