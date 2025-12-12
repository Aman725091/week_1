import numpy as np
# arr=np.array([1,2,4,5,6,7,8,9,4,5])
# matrix= np.array([[2,3,5],[5,7,9],[9,8,7]])
# arr1=np.array_split(arr,5)
# arr2=np.vsplit(matrix,3)
# print(arr2)
# # print(arr1)



price=[100,200,334,54,67,90,345]
quantity=[10,3,4,5,2,3,4,2]
np.array(price)
np.array(quantity)
print(price,"\n" ,quantity)

sum= np.cumprod([price,quantity])
print(sum)