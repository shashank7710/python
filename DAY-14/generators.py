# Generators -  generators are iterators that yield items one at a time and only when required. 
# They are more memory efficient than lists, especially for large datasets.

def simple_generator():
    yield 1
    yield 2
    yield 3
result = simple_generator()
print(result)  # <generator object simple_generator at 0x...>
print(next(result))  # 1
print(next(result))  # 2
print(next(result))  # 3

def fibonacci_generator(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

fib = fibonacci_generator(10)
for _ in range(10):
    print(next(fib))

def demo():
    print("start")
    yield 10
    print("middle")
    yield 20
    print("end")
    yield 30
r = demo()
for _ in range(2):
    print(next(r))

def numbers():
    for i in range(1,6):
        yield i 
for x in numbers():
    print(x)

#genetor expression
nums = (x*x for x in range(1,6))
for _ in range(4):
    print(next(nums))

# we use generator to generator values at a time instead of storing all values in memory.
# This is especially useful for large datasets or infinite sequences.
# a normal function returns all values at once, 
# while a generator yields one value at a time, allowing for more efficient memory usage.

EVEN = (x for x in range(1,21) if x%2==0)
for _ in EVEN:
    print(next(EVEN))

    