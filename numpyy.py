# numpy = numarical python
# its known for its speed 
# used to do all types of numarical problems

import numpy as np
# arr = np.array([1,2,3,4,5])

arr1 = np.array([1,2,3,4,5,0])
arr2 = np.array([10,11,12,13,14,16])
print(arr1+arr2)
print(arr1.shape)
print(arr1.reshape((2,3)))


# Brodcasting in array
print(arr1+1)
print(np.random.randint(3,9999))

n = np.array([1,2,3,4,np.nan, 5,7,10])
print(np.isnan(n))
print(n)