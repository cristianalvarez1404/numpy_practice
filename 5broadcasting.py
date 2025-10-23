import numpy as np

#broadcasting allows Numpy to perform operations on arrays
#with differents shapes by virtually expanding dimensions
#so they match the larger arrays's shape.

# array_1 = np.array([[1, 2, 3, 4],
#                     [5, 6, 7, 8],
#                     [9, 10, 11, 12],
#                     [13, 14, 15, 16]  
#                   ])
# array_2 = np.array([[1, 2], [2, 3], [3, 4], [4, 5]])

# print(array_1.shape)
# print(array_2.shape)
# print(array_1 * array_2)

array1 = np.array([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]])
array2 = np.array([[1],
                   [2],
                   [3],
                   [4],
                   [5],
                   [6],
                   [7],
                   [8],
                   [9],
                   [10]
                  ])


print(array1.shape)
print(array2.shape) 
print(array1 * array2)