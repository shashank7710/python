#functions-
#block of code that is designed to perform a specific task
# function syntax:
# def function_name(parameters):
    #code block
def greet_user():
    print("Hello!")  #function body

greet_user()    #function calling


#user defined functions

#types of functions 

# type-1: no parameters, no return Value

#example
def greet():
    print("hello")
greet()

#type-2: parameters, but no return value

def greet(name):
    print("hello", name)
greet("shiva")

#type-3: no parameter, but return value

def get_number():
    return 10000
print(get_number())

#type-4: parameters, return value

def add(a,b):  #a,b are parameters
    return a+b
print(add(10,5))  #10,5 are arguments


#returning multiple values

def cal(a, b):
    add = a+b
    sub = a-b
    return add, sub
x, y = cal(20, 10)
print(x)
print(y)

#positional arguments 
#arguments are matched based on their position 
#order is important

def student(name, age):
    print("Name:", name)
    print("Age:", age)
#funtion calling
student("Abhi", 22)

#keyword arguments

def student(name, age):
    print("Name:", name)
    print("Age:", age)
#funtion calling
student(age=22, name="Abhi")

#default arguments

def greet(name="students"):
    print("hello!", name)
greet()


def greet(name="students"):
    print("hello!", name)
greet()                             #output: hello! students


def greet(name="students"):
    print("hello!", name)
greet("john")                    #output: hello! john

#if we dont give argument it takes default argument which is student

#variable - Length arguments (*args)

def add(*numbers):
    total = 0
    for num in numbers:
        total += num 
    return total
print(add(20,5))
print(add(1,2,10,40,5,8,9))

#*args - it collects multiple positional arguments into a tuple

#keyword Variable - Length Arguments(**kargs)
#**kargs - dictionary

def student_details(**details):
    print(details)
student_details(
    name="shiva",
    age= 22,
    city="gdk"
)


def example(*args,**kargs):
    print(args)
    print(kargs)
example(10,20,30, name = "Abhiu", age=21)