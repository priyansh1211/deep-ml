import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    try:
        arr = np.array(a)
    except(TypeError, ValueError):
        return []

    if new_shape[0] * new_shape[1] != arr.size:
        return []
    
    reshaped_matrix = arr.reshape(new_shape).tolist()

    return reshaped_matrix