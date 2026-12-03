# List Comprehension - is a concise way to create lists in Python. 
# create list using loop
# [expression for item in iterable]
nums = [i for i in range(1,6)]
print(nums)

squares = [i*i for i in range(1,6)]
print(squares)

names = ["ram", "sid", "shiva"]
r = [name.upper() for name in names]          # it changes the names in upper case
print(r)

# list comprehension with if

# nums=[]
# for i in range(1,11):
#     if i %2==0:
#         nums.append(i)
# print(nums)

# above code in list comprehension

nums = [ i for i in range(1,11) if i%2 == 0]
print(nums)

#filtering values
nums = [5,10,20,30,35]
r = [i for i in nums if i>20]
print(r)

#nested list comprehension

n = [(i,j) for i in range(1,4) for j in range(1,4)]
print(n)

matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

r = [i for row in matrix for i in row]
print(r)


