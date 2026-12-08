# Numpy:
import numpy as np
arr = np.array([1, 2, 3, 4, 5])
arr.ndim
print(arr.ndim)
print(arr)
arr = np.array(34)
print(arr.ndim)
a = np.array([])
print(a.ndim)
a = np.array([[[[]]]])
print(a.ndim)
print(a.shape)
range = np.arange(1, 10)
print(range)
range = np.arange(1, 10, 2)
print(range)
arr = np.linspace(0, 1, 5) # start,stop,no.of values b/w them
print(arr)
# Logarithmic scale array:
arr = np.logspace(1, 3, 3)
print(arr)
arr = np.logspace(1, 3, 2)
print(arr)
# Array full of zeros:
arr = np.zeros(5)
print(arr)
arr = np.zeros([2, 3])
print(arr)
arr = np.ones([4, 2], dtype = int)
print(arr)
# Create an array full of any value:
arr = np.full(10, 2)
print(arr)
arr = np.full([2, 4], 7)
print(arr)
# Uninitialized array:
arr = np.empty([3, 2])
print(arr)
# Random floats(0 to 1):
arr = np.random.rand(10)
print(arr)
arr = np.random.rand(2, 3)
print(arr)
# Random floats from std. normal distribution:
arr = np.random.randn(2, 3)
print(arr)
# Random integers:
arr = np.random.randint(10, 100)
print(arr)
arr = np.random.randint(10, 100, size = (2, 3))
print(arr)
# Numpy data types & type casting:
arr = np.array([1, 2, 3.1, 4.5])
print(arr)
print(type(arr))
lst = ["string", 1, 2, 5.6]
arr = np.array(lst)
print(arr)
arr = np.array([1, 2, 3, 4], dtype = np.float64)
print(arr.dtype)
arr = np.array([1, 2, 3])
print(arr.dtype)
new_arr = arr.astype(np.float64)
print(new_arr)
print(new_arr.dtype)
new_arr2 = new_arr.astype(np.int64)
print(new_arr2)
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr)
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.itemsize)
# Array reshape:
arr = np.array([1, 2, 3, 4, 5, 6])
reshaped = arr.reshape(2, 3)
print(reshaped)
reshape2 = reshaped.reshape(3, 2)
print(reshape2)
# Ravel : convert 1D array
ravel = reshape2.ravel()
print(ravel)
ravel[0] = 100
print(ravel)
print(reshape2)
# Flatten : convert 1D array returns a copy of the array
flat = reshape2.flatten()
print(flat)
flat[0] = 1
print(flat)
print(reshape2)
# Arithmetic operations on arrays:
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a ** 2)
print(a // b)
print(b // a)
print(b % a)
# Universal functions:
arr = np.array([1, 4, 9, 16])
# square root
print(np.sqrt(arr))
# exponential
print(np.exp([1, 2]))
# sine function
angles = np.array([0, np.pi, np.pi/2])
print(np.sin(angles))
# Indexing & Slicing:
a = [1, 2, 3, 4, 5]
print(a[-1:-4])
a = [1, 2, 3, 4, 5]
print(a[-1:-4:-1])
a = [1, 2, 3, 4, 5]
print(a[: : 2])
arr = np.array([10, 20, 30, 40, 50])
print(arr[: : 2])
print(arr[-1])
# Matrix:
matrix = np.array([[1, 2, 3],
[4, 5, 6],
[7, 8, 9]])
print(matrix[0:2,:])
print(matrix[1:, 1:])
# Index Arrays : Advanced Indexing
# np.take - built in function to perform indexing & slicing
arr = np.array([10, 20, 30, 40, 50])
ind = [0, 2]
print(np.take(arr, ind))
# Iterating with nditer():
arr = np.array([[1, 2], [3, 4]])
for x in np.nditer(arr):
    print(x, end = " ")
# ndenumerate():
arr = np.array([[1, 2], [3, 4]])
for ind, x in np.ndenumerate(arr):
    print(ind, x)
# Views vs Copies:
arr = np.array([1, 2, 3, 4, 5])
view = arr[1 : 3]
print(view)
view[0] = 200
print(view)
print(arr)
arr = np.array([1, 200, 3, 4, 5])
copy = arr[1 : 3].copy()
print(copy)
copy[0] = 2
print(copy)
print(arr)
# Transpose of a matrix:
arr = np.array([[1, 2], [3, 4]])
print(arr) 
print(arr.transpose())      
# Swapaxes: swap 2 specific axes in a matrix
arr = np.array([[[1, 2], [3, 4]]]) 
print(arr.shape)
arr = np.array([[[1, 2], [3, 4]]])
swap = np.swapaxes(arr, 0, 1)
print(swap.shape)
# Concatenation:
a = np.array([1, 2])
b = np.array([3, 4])
combine = np.concatenate((a, b))
print(combine)
arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[5, 6], [7, 8]])
print(np.vstack((arr1, arr2)))  # vstack : vertical stack
print(np.hstack((arr1, arr2)))  # hstack : horizontal stack
print(np.stack((arr1, arr2), axis = 0))  # axis = 0 = Rows
print(np.stack((arr1, arr2), axis = 1))  # axis = 1 = columns
# Splitting Arrays:
arr1 = np.array([[1, 2], [3, 4], [5, 6], [7, 8]])
print(arr1)
print(np.split(arr1, 2))
print(np.split(arr1, 4))
print(np.hsplit(arr1, 2))
# Repeating:
arr = np.array([1, 2, 3])
print(np.repeat(arr, 2))
# Tile : repeat my whole array
print(np.tile(arr, 2))
# Aggregate functions:
arr = np.array([1, 2, 3])
print(np.sum(arr))
print(np.mean(arr))
print(np.median(arr))
print(np.std(arr))
print(np.var(arr))
print(np.max(arr))
print(np.min(arr))
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(np.sum(matrix, axis = 1))
print(np.sum(matrix, axis = 0))
# Cumulative operations:
arr = np.array([1, 2, 3])
print(np.cumsum(arr))
print(np.cumprod(arr))
# Conditional Based choices:
# Where:
arr = np.array([1, 2, 3])
result = np.where(arr < 2, "low", "high")
print(result)
# argwhere : row - column positions for 2D arrays
arr = np.array([10, 25, 35, 50])
print(np.argwhere(arr > 0))
mask = np.logical_and(arr > 15, arr < 35)
print(mask)
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(np.argwhere(matrix > 5))
# Logical AND : 
arr = np.array([100, 2, 3, 4, 5, 6])
mask = np.logical_and(arr>3, arr<6)
print(mask)
print(arr[mask])
# logical OR :
mask = np.logical_or(arr<4, arr>5)
print(mask)
print(arr[mask])
arr = np.array([0, 1, 5, 0, 5])
print(np.nonzero(arr))
# Broad casting:
image = np.array([[200, 150], [100, 250]])
print(image)
brightness = image + 50
print(brightness)
print(image.shape)
# Vectorization : 
# np.vectorize() - convert a regular function to be applied on an array
def square(x):
    return x*x
vfunc = np.vectorize(square)
arr = np.array([100, 2, 3, 4, 5, 6])
print(vfunc(arr))
# Dealing with missing values:
# np.nan - not a number
a = np.array([1, 2, np.nan, 4])
print(a)
print(np.isnan(a))
b = np.array([1, np.nan, np.inf, 10.2, 40])
print(np.isinf(b))
new_b = np.nan_to_num(b)  # remove nan/infinite values
print(new_b)     

