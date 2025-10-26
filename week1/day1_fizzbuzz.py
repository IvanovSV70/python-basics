# week1/day1_fizzbuzz.py
from typing import List


def fizzbuzz(n: int) -> List[str]:
    """
    Возвращает список fizzbuzz от 1 до n.

    Args:
        n (int): верхняя граница (включительно)

    Returns:
        List[str]: результат
    """
    return [
        (
            "FizzBuzz"
            if i % 15 == 0
            else "Fizz" if i % 3 == 0 else "Buzz" if i % 5 == 0 else str(i)
        )
        for i in range(1, n + 1)
    ]


# Тест
if __name__ == "__main__":
    result = fizzbuzz(100)
    print(result[:15])  # Первые 15 элементов
    print(f"Всего: {len(result)} элементов")
