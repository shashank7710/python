#recursion - function that calls itself
def count_down(n):
    #Base case
    if n == 0:
        return
    #recursive case
    print(n)
    count_down(n-1)

count_down(5)

def factr(n):
    if n<=1:
        return 1
    return n*factr(n-1)
print(factr(5))



