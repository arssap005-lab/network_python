"""
Домашнее задание 3: Multiprocessing ⚡

У вас есть числа, для каждого нужно вычислить сложную функцию (CPU-bound).
Через потоки не ускорить — GIL мешает. Нужно распараллелить через
multiprocessing.Pool.

Задания:
    3.1 — Распараллелить вычисление через Pool
    3.2 — Сравнить производительность threading vs multiprocessing

📖 См. лекцию 1, раздел 4 (Multiprocessing) и пример:
   lectures/01_lecture/examples/03_multiprocessing/02_cpu_bound.py
"""
from multiprocessing import Pool
from concurrent.futures import ThreadPoolExecutor


# ═══════════════════════════════════════════════════════════
# ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ — не меняйте их
# ═══════════════════════════════════════════════════════════


def is_prime(n: int) -> bool:
    """Проверка числа на простоту (CPU-bound)."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def heavy_compute(x: int) -> int:
    """'Тяжёлая' функция: сумма простых чисел до x."""
    total = 0
    for n in range(2, x + 1):
        if is_prime(n):
            total += n
    return total


# ═══════════════════════════════════════════════════════════
# ЗАДАНИЕ 3.1 — Пул процессов
# ═══════════════════════════════════════════════════════════


def compute_sequential(numbers: list[int]) -> list[int]:
    """Вычислить heavy_compute для каждого числа ПОСЛЕДОВАТЕЛЬНО.

    Просто для сравнения с параллельной версией.
    """
    # TODO: реализуйте
    results = []
    for i in numbers:
        results.append(heavy_compute(i))
    return results


def compute_parallel_pool(numbers: list[int], processes: int = 4) -> list[int]:
    """Вычислить heavy_compute через multiprocessing.Pool.

    Требования:
        - Использовать Pool(processes) как context manager
        - Результаты в порядке numbers
    """
    # TODO: реализуйте
    import sys
    import os
    
    if "task" in sys.modules:
        sys.modules["task"].heavy_compute = heavy_compute
        sys.modules["task"].is_prime = is_prime
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    if current_dir in sys.path:
        sys.path.remove(current_dir)
    sys.path.insert(0, current_dir)


    with Pool(processes) as pool:
        result = pool.map(heavy_compute, numbers)
    return result


# ═══════════════════════════════════════════════════════════
# ЗАДАНИЕ 3.2 — ThreadPool vs Pool (сравнение)
# ═══════════════════════════════════════════════════════════


def compute_with_threads(numbers: list[int], workers: int = 4) -> list[int]:
    """Вычислить heavy_compute через ThreadPoolExecutor.

    Должно работать МЕДЛЕННЕЕ, чем Pool, из-за GIL.
    """
    # TODO: реализуйте
    with ThreadPoolExecutor(workers) as pool:
        result = pool.map(heavy_compute, numbers)
    return list(result)
