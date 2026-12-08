import numpy as np


def make_hours():
    return np.arange(0, 24, 3).tolist()


def vector_report(values):
    arr = np.asarray(values, dtype=float)
    return {
        "third": arr[2],
        "last": arr[-1],
        "middle": arr[2:6].tolist(),
        "every_second": arr[::2].tolist(),
        "reversed": arr[::-1].tolist(),
    }


def change_vector(values):
    arr = np.asarray(values, dtype=float).copy()
    arr[2:5] = 99
    arr[::2] = -1
    return arr.tolist()


def cap_above(values,limit):
    arr = np.asarray(values, dtype=float).copy()
    arr[arr > limit] = limit
    return arr.tolist()


def celsius_to_fahrenheit(values):
    arr = np.asarray(values, dtype=float)
    return (arr * 9 / 5 + 32).tolist()

print(vector_report([0, 3, 6, 9, 12, 15, 18, 21]))
print(make_hours())          
print(change_vector([1, 2, 3, 4, 5, 6]))
print(cap_above([10, 20, 30, 40], 25)) 
print(celsius_to_fahrenheit([0, 100]))
