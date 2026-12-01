# Scope - scope is the region where a variable is recognized. 
# A variable is only available from inside the region it is created. This is called scope.
# 1) Local scope - A variable created inside a function belongs to the local scope of that function,
# and can only be used inside that function.

# def display():
#     name = "Shashank"
#     age = 21
#     print(name)
#     print(age)
# display()
# print(name)  #name is not defined

#different functions can have varaibles with same name
#Example

def first():
    x=10
    print(x)
def second():
    x=20
    print(x)

first()
second()

# 2) Global scope - A variable created in the main body of the Python code 
# is a global variable and belongs to the global scope.

name = "Shashank"
age = 21

def display():
    print(name)
    print(age)
display()

def display():
    name = "shiva"
    print(name)
    print(age)
print(name)            #printing global variable
display()              #printing local variable

#gives priority to local variable over global variable if both have same name

x = 10  #global variable
def display():
    global x           #global keyword is used to access global variable inside a function
    x = 20             #local variable
    print(x)
display()
print(x)              #prints 20 because global variable is modified inside the function using global keyword

#pass by value - when a copy of the variable is passed to the function, 
# the original variable remains unchanged.

def modify_value(x):
    x = 20
    print("Inside function:", x)

y = 10
print("Before function call:", y)
modify_value(y)
print("After function call:", y)

def add_10(x):
    x += 10
    print("Inside function:", x)
nums = 50
add_10(nums)
print("After function call:", nums)


#pass by reference - when a reference to the variable is passed to the function,
# the original variable can be modified inside the function.

def modify_list(lst):
    lst.append(4)
    print("Inside function:", lst)

my_list = [1, 2, 3]
print("Before function call:", my_list)
modify_list(my_list)
print("After function call:", my_list)

