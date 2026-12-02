# lambda function - an anonymous function expressed as a single statement. 
# It can take any number of arguments, but can only have one expression.
# lambda functions are often used as a short-term solution for small tasks, 
# especially when passing a function as an argument to higher-order functions like map(), filter(), and reduce().
#lambda syntax: lambda arguments: expression

#lambda function with one argument
square = lambda x: x ** 2
print(square(5))            # Output: 25

#lambda with multiple  parameters

add = lambda x,y: x + y
print(add(5,6))

add = lambda x,y,z: x+y+z
print(add(10,2,5))

#lambda with if-else condition

check = lambda x: "even" if x%2==0 else "odd"
print(check(5))
print(check(10))

#when should we use lambda function?
#1. When you need a small function for a short period of time.
#2. When you want to create a simple function without defining it with the def keyword.
#3. When you need to pass a function as an argument to another function.
#map() function, filter() function, reduce() function are some of the higher-order functions that can take a function as an argument.

#map() function - applies a given function to all items in an iterable (like a list) and returns a map object (which is an iterator).

nums = [1, 2, 3, 4, 5]
squared_nums = list(map(lambda x: x ** 2, nums))
print(squared_nums)

# map without lambda

def squares(x):
    return x**2

nums = [1,2,3,4,5]
result = map(squares, nums)
print(list(result))

#filter() - its is only used when we want to select only elements that satisfy condition

# syntax : filter(function, iteration)

nums = [1,2,3,4,5,6]
result = filter(lambda x: x%2==0, nums)
print(list(result))

# reduce() - it is used to apply a function to an iterable and reduce 
# it to a single cumulative value. It is part of the functools module.

from functools import reduce

nums = [1,2,3,4,5,6,7,8,9,10]
result = reduce(lambda x,y: x+y, nums)
print(result)
