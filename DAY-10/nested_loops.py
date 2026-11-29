#nested loops
#example of nested loops

# for i in range(0,2):
#     for j in range(0,2):
#         print(i,j)

#star pattern
#increasing triangle
# *
# **
# ***
# ****
# *****

# for i in range(1,6):
#     for j in range(i):
#         print("*", end="")
#     print()

# for i in range(1,6):
#     for j in range(i):
#         print("*", end="_")
#     print()


#*****
# ****
# ***
# **
# *


for i in range(5,0,-1):
    for j in range(i):
        print("*", end="")
    print()

# *****
# *****
# *****
# *****
# *****

# for i in range(5):
#     for j in range(5):
#         print("*", end="")
#     print()

# ******
# ******
# ******

for i in range(1,4):
    for j in range(6):
        print("*", end="")
    print()

#     *
#    **
#   ***
#  ****
# *****

for i in range(1,6):
    for j in range(5-i):
        print(" ",end="")
    for j in range(i):
        print("*", end="")
    print()

#pyramid triangle

#     *    
#    ***   
#   *****  
#  ******* 
# *********

for i in range(1,6):
    for j in range(5-i):
        print(" ",end="")
    for j in range(2*i-1):
        print("*", end="")
    print()