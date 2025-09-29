from typing import List, Tuple

def find_min_max(arr: List[int]) -> Tuple[int, int]:
    """
    Пошук мінімального та максимального елементів у масиві
    методом 'розділяй і володарюй'.
    Повертає кортеж (min, max).
    """

    # базовий випадок: якщо масив має 0 елементів
    if len(arr) == 0:
        print("Порожній масив")
        return None, None

    # базовий випадок: якщо масив має 1 елемент
    if len(arr) == 1:
        return arr[0], arr[0]

    # базовий випадок: якщо масив має 2 елементи
    if len(arr) == 2:
        return (arr[0], arr[1]) if arr[0] < arr[1] else (arr[1], arr[0])

    # рекурсивний випадок: ділимо масив на дві половини
    mid = len(arr) // 2
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])

    # об’єднуємо результати
    return min(left_min, right_min), max(left_max, right_max)


# Тестування
if __name__ == "__main__":
    data = []
    mn, mx = find_min_max(data)
    print(f"Мінімум: {mn}, Максимум: {mx}")
