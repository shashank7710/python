#palindrome number

# num = int(input("Enter a number: "))
# original = num
# reverse = 0
# while num >0:
#     digit = num%10
#     reverse = reverse * 10 + digit
#     num //= 10
# if original == reverse:
#     print("palindrome")
# else:
#     print("not a palindrome")

#factorial

# 4! = 4*3*2*1 = 24

# num = int(input("enter a number :"))
# factorial = 1
# while num>0:
#     factorial *= num
#     num -=1
# print(factorial) 

#fibonacci series

n = int(input("Enter the number of terms: "))
a, b = 0, 1
for _ in range(n):
    print(a, end=' ')
    a, b = b, a + b
