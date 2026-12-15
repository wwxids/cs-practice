
import numpy as np


def make_table(rows,columns):
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(matrix, row_start, row_stop,
              column_start, column_stop):
    return np.array(matrix)[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(matrix, row_start, row_stop,
                      column_start, column_stop,
                      value):
    result = np.array(matrix).copy()
    result[row_start:row_stop, column_start:column_stop] = value
    return result.tolist()


def matrix_vector_product(matrix,vector):
    return (np.array(matrix) @ np.array(vector)).tolist()


def matrix_multiply(left,right):
    return (np.array(left) @ np.array(right)).tolist()


def transpose_matrix(matrix):
    return np.array(matrix).T.tolist()


def solve_system(matrix,vector):
    result = np.linalg.solve(np.array(matrix), np.array(vector))
    return np.round(result, 6).tolist()


def tensor_channel_mean(tensor):
    return np.array(tensor).mean(axis=-1).tolist()


def point_distance(first, second):
    return round(float(np.linalg.norm(np.array(first) - np.array(second))), 6)


print("make table(3,4)")
table  = make_table(3,4)
print(table)

print("rectangle(table,1,3,1,3)")
print(rectangle(table,1,3,1,3))

print("replace_rectangle(table,1,3,1,3,0)")
print(replace_rectangle(table,1,3,1,3,0))

print("matrix_vector_product")
print(matrix_vector_product([[1,2],[3,4]],[5,6]))

print("matrix_multiply")
print(matrix_multiply([[1,2],[3,4]],[[5,6],[7,8]]))

print("transpose_matrix")
print(transpose_matrix([[1,2,3],[4,5,6]]))

print("solve_system")
print(solve_system([[2,1],[1,3]],[5,10]))

print("tensor_channel_mean")
print(tensor_channel_mean([[[1,2,3],[4,5,6]]]))

print("point_distance")
print(point_distance([0,0],[3,4]))
