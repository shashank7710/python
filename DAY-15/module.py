# module is a collection of functions and variables that can be used in other programs.
# It allows for code reusability and organization.
import calculator

print(calculator.add(10,20))
print(calculator.subtract(20,10))
print(calculator.multiply(5,6))
print(calculator.divide(50,5))


#types of modules

#1.built-in/standard Library Modules
#these come with python

#Eg: math, random, sys, os, datatime, statistics, calculator

import math
print(math.sqrt(25))
print(math.pow(2,3))
print(math.ceil(4.2))
print(math.floor(4.8))
print(math.factorial(5))
print(math.pi)
radius=5
area = math.pi*radius**2
print(area)


from calculator import *
print(calculator.add(10,20))

#Third party modules:
#requests, django, Flask, pandas, numpy


import random
number = random.randint(1,10)
print(number)

names = ["s","v","g","a"]
name = random.choice(names)
print(name)

nums=[1,2,3,4,5]
random.shuffle(nums)
print(nums)


# sys module

# import sys
# print(sys.version)

#sys.argv - contains command Line arguments
# name = sys.argv[1]
# print("Hello", name)

# age = 15
# if age<19:
#     print("Not Eligible")
#     sys.exit()
# print("Eligible")

#platform module

import platform

#platform.system() - returns os name

# print(platform.system())
# print(platform.version())
# print(platform.machine())
# print(platform.processor())

if platform.system() == "Windows":
    print("Running on windows")
elif platform.system() == "Linux":
    print("Running on Linux")

