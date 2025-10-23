import numpy as np

#aggregate functions = summarize data and typically return a single value

array = np.array([[1,2,3,4,5], 
                  [6,7,8,9,10]
                ])
array_1 = np.array([[1,2,3,4,5]])
array_2 = np.array([[6,7,8,9,10]])

# print(array_1 + array_2)
# print(np.sum(array))
# print(np.mean(array))
# print(np.std(array))
# print(np.var(array))
# print(np.min(array))
# print(np.max(array))
# print(np.argmin(array))
# print(np.argmax(array))
print(np.sum(array, axis=0))
print(np.sum(array, axis=1))
