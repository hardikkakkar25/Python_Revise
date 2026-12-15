import numpy as np


# 1D array in np

arr1 = np.array([1,2,2,34,4])
print(arr1)
print(arr1.shape)


arr2 = np.array([1,2,3,4,5])
arr2 = arr2.reshape(1,5)
print(arr2.shape)


arr3 = np.array([[1,2,3,4,5],[6,7,8,9,10]])

arr4 = np.ones((3,6))
print(arr4)


#identity matrix - diagonal elements are one

arr5 = np.eye(4)
print(arr5)


#vectorised operations

num1 = np.array([1,2,3,4,5]).reshape(1,5)
num2 = np.array([10,20,30,40,50]).reshape(1,5)

print(num1+num2)
print(num1-num2)
print(num1*num2)


#universal functions

#square root
print(np.sqrt(num1))
#log
print(np.log(num1))


##### Normalization 

## change my data to have mean of 0 and standard deviation of 1

data = np.array([1,2,3,4,5])
# calculate the mean and standard deviation 
mean = np.mean(data)
std_dev = np.std(data)

#normalize the data 
normalised_data = (data-mean)/std_dev
print("normalised data",normalised_data)
