# import numpy as np

# # print(np.__version__)


# my_list = [1, 2, 3, 4, 5]
# array = np.array(my_list)

# print(array * 3)
# print(type(array))


### Multidimensional Arrays

# import numpy as np
# arrary = np.array([['A', 'B' , 'C'], 
#                    ['D', 'E', 'F'], 
#                    ['G', 'H', 'I']])
# print(arrary.ndim)

# # 2 dimensional array may refers to as matrix. It has rows and columns.

# arrary2 = np.array([[['A', 'B' , 'C'],['D', 'E', 'F'],['G', 'H', 'I']],
#                    [['J', 'K' , 'L'],['M', 'N', 'O'],['P', 'Q', 'R']]])
# print(arrary2.ndim)

# print(arrary2.shape) # shape of the array

# print(arrary2[0][2][1]) # accessing the element of the array

# word = arrary2[0, 0, 1] + arrary2[0,1,1] + arrary2[0, 0, 0] + arrary2[ 1, 2, 2]

# print(word)


#### Slicing of Numpy Array
# import numpy as np

# arrary = np.array([[1, 2, 3, 4],
#                    [5, 6, 7, 8],
#                    [9, 10, 11, 12],
#                    [13, 14, 15, 16],
#                    [17, 18, 19, 20],
#                    [21, 22, 23, 24],
#                    [25, 26, 27, 28],
#                    [29, 30, 31, 32]])

#arrary[start:end:step]

#print(arrary[2::3]) # this is the way to ouput the rows of the array starting from 2nd index and then every 3rd row after that.
#print(arrary[:, 1]) # this is the way to output the last column of the array.

# using -1 to access the last element of the array. using -2 to access the second last element of the array and so on.

# print(arrary[:, 0:-1:2]) # this is the way to output all the columns of the array except the last column.
# print(arrary[3:5, 2:3 ]) # This is the way to output the rows of the array starting from 3rd index to 5th index and then every 2nd column after that.


### Arithemetic

import numpy as np
# Scalar arithmetic
# arrary = np.array([1, 2, 3, 4, 5])
# print(arrary + 1)
# print(arrary - 3)
# print(arrary * 5)
# print(arrary / 8)
# print(arrary ** 4)


## Vectorized Math funcs
# arrary_2 = np.sqrt(arrary)
# print(np.sqrt(arrary)) # square root of the array
# print(np.exp(arrary)) # exponential of the array
# print(np.round(arrary_2)) # round off the array
# print(np.floor(arrary_2)) # floor of the array
# print(np.ceil(arrary_2)) # ceil of the array

#exercise
# radii = np.array([1, 2, 3, 4, 5])
# print(np.pi * radii ** 2) # area of the circle

# # Element-wise arithmetic
# arrary_1 = np.array([1, 2, 3, 4, 5])
# arrary_2 = np.array([6, 7, 8, 9, 10])

# print(arrary_1 + arrary_2) # addition of two arrays
# print(arrary_1 - arrary_2) # subtraction of two arrays
# print(arrary_1 * arrary_2) # multiplication of two arrays
# print(arrary_1 / arrary_2) # division of two arrays
# print(arrary_1 ** arrary_2) # exponentiation of two arrays

#### Comparison operations

# scores = np.array([90, 80, 70, 60, 50])
# print(scores > 100) # greater than 100
# print(scores < 100) # less than 100
# print(scores >= 70) # greater than or equal to 70

### brocasting
# what is broadcasting? 
# Broadcasting is a powerful mechanism that allows numpy to work with arrays of different shapes when performing arithmetic operations.
# what is required for broadcasting?
# 1. The dimensions of the arrays must be compatible.
# what is compatible?
# 1. If the arrays have a different number of dimensions, the shape of the one
#    with fewer dimensions is padded with ones on its leading (left) side.
# (1,10) and (10,1) are compatible because the first array can be reshaped to (10,10) and then the operation can be performed.
# import numpy as np

# arrary1 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
# arrary2 = np.array([[1], [2], [3]])

# print(arrary1.shape)
# print(arrary2.shape)

# print(arrary1 * arrary2) # broadcasting the array

#### Aggregate functions
# import numpy as np
# arrary = np.array([[1, 2, 3, 4, 5],
#                    [6, 7, 8, 9, 10],
#                    [11, 12, 13, 14, 15],
#                    [16, 17, 18, 19, 20]])

# print(np.sum(arrary)) # sum of all elements in the array
# print(np.mean(arrary)) # mean of all elements in the array
# print(np.std(arrary)) # standard deviation of all elements in the array
# print(np.var(arrary)) # variance of all elements in the array
# print(np.min(arrary)) # minimum of all elements in the array
# print(np.max(arrary)) # maximum of all elements in the array
# print(np.argmin(arrary)) # index of minimum of all elements in the array
# print(np.argmax(arrary)) # index of maximum of all elements in the array

# print(np.sum(arrary, axis=0)) # sum of all elements in the array along the columns
# print(np.sum(arrary, axis=1)) # sum of all elements in the array along the rows     


#### Filtering
## Filtering = selecting elements from an array based on some condition.
# import numpy as np

# ages = np.array([[5, 10, 15, 20, 25, 30, 35, 40], 
#                  [45, 50, 55, 60, 65, 70, 75, 80], 
#                  [85, 90, 95, 100, 105, 110, 115, 120], 
#                  [125, 130, 135, 140, 145, 150, 155, 160], 
#                  [165, 170, 175, 180, 185, 190, 195, 200], 
#                  [205, 210, 215, 220, 225, 230, 235, 240], 
#                  [245, 250, 255, 260, 265, 270, 275, 280], 
#                  [285, 290, 295, 300, 305, 310, 315 ,320]])


# # teenagers = ages[ages <18]
# # print(teenagers) # output the ages of teenagers

# # adults = ages[(ages < 18) | (ages <= 60)]
# # print(adults) # output the ages of adults

# # seniors = ages[ages >= 65]
# # print(seniors) # output the ages of seniors

# # evens = ages[ages % 2 == 0]
# # print(evens) # output the even ages

# # odds = ages[ages % 2 != 0]
# # print(odds) # output the odd ages

# adults = np.where(ages >= 18, ages, 0) # output the ages of adults and replace the ages of teenagers with 0
# print(adults)

#### Random Numbers
import numpy as np
# rng = np.random.default_rng()
# print(rng.integers(low = 1, high = 101, size= (3,2))) # output the random integers between 1 and 100 in a 3x2 array
# np.random.seed(seed=1)
# print(np.random.uniform(low = -1, high = 1, size = 3)) # output the random floats between -1 and 1 in a 1x3 array

rng =np.random.default_rng()

people = np.array(["👦🏻","👩🏽‍🦱","👨🏿‍🦳","👩🏼‍🦰","👨🏽‍🦱","👩🏾‍🦳","👨🏻‍🦰","👩🏿‍🦱", "👩🏿‍🦰","👨🏾‍🦳","👩🏼‍🦱","👨🏿‍🦰","👩🏽‍🦳","👨🏻‍🦱","👩🏾‍🦰","👨🏼‍🦳"])
print(rng.choice(people, size = (4,4))) # output the random people in a 4x4 array