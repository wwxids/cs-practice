import numpy as np


def make_hours():
    """Вектор часов: от 0 до 21 с шагом 3."""
    return np.arange(0, 24, 3).tolist()


def vector_report(values):
    """Третий, последний, средний срез, каждый второй и развёрнутый вектор."""
    arr = np.asarray(values, dtype=float)
    return {
        "third": arr[2],
        "last": arr[-1],
        "middle": arr[2:6].tolist(),
        "every_second": arr[::2].tolist(),
        "reversed": arr[::-1].tolist(),
    }


def change_vector(values):
    """В копии: индексы 2–4 → 99, затем каждый второй → -1."""
    arr = np.asarray(values, dtype=float).copy()
    arr[2:5] = 99
    arr[::2] = -1
    return arr.tolist()


def cap_above(values,limit):
    """Все значения больше limit заменяются на limit (одна маска)."""
    arr = np.asarray(values, dtype=float).copy()
    arr[arr > limit] = limit
    return arr.tolist()


def celsius_to_fahrenheit(values):
    """Перевод всего вектора C → F без цикла."""
    arr = np.asarray(values, dtype=float)
    return (arr * 9 / 5 + 32).tolist()
