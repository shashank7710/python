# weight= int(input("weight="))
# r=input("(L)bs or (K)gs: ")
# if r.lower()=="l":
#     print(f'weight = {weight * 0.45}')
# elif r.lower()=="k":
#     print(f'weight = {weight / 0.45}')


# n=int(input("number: "))
# if n % 2 == 0:
#     print("even")
# else:
#     print("odd")


# n=int(input("number: "))
# N=[10,20,30,40,50,20,40]
# d=[]
# for i in N:
#     if i not in d:
#         d.append(i)
# print(d)


# import sys 
# player1=input("enter your name:" )
# player2=input("enter your name:" )
# p1_answer=input(f"{player1} enter your answer: ")
# p2_answer=input(f"{player2} enter your answer: ")

# def compare_answers(ans1, ans2):
#     if ans1 == ans2:
#         return "It's a tie!"
#     elif ans1 == "rock":
#         if ans2 == "scissors":
#             return f"{player1} wins!"
#         else:
#             return f"{player2} wins!"   
#     elif ans1 == "paper":
#         if ans2 == "rock":
#             return f"{player1} wins!"
#         else:
#             return f"{player2} wins!"
#     elif ans1 == "scissors":
#         if ans2 == "paper":
#             return f"{player1} wins!"
#         else:
#             return f"{player2} wins!"
#     else:
#         return "Invalid input! Please enter rock, paper, or scissors."
# print(compare_answers(p1_answer.lower(), p2_answer.lower()))


# guessing game one 
# import random
# guess=0
# rn=random.randint(1,10)
# count=0
# while guess != rn and guess != "quit":
#     guess=input("guess a number between 1 and 10 or type 'quit' to exit: ")
#     if guess.lower()=="quit":
#         print("you quit the game")
#         break
#     guess=int(guess)
#     count+=1
#     if guess<rn:
#         print("too low")
#     elif guess>rn:
#         print("too high")
#     elif guess>10:
#         print("number is out of range")
#     else:
#         print("you guessed it!")
#         print(f"you guessed it in {count} tries!")
# input("press enter to exit")


# List Overlap Comprehensions
# import random
# list1 = random.sample(range(100), 10)
# list2 = random.sample(range(100), 10)
# overlap = [x for x in list1 if x in list2]
# result = []
# for i in overlap:
#     if i not in result:
#         result.append(i)
# print(f"List 1: {list1}")
# print(f"List 2: {list2}")
# print(result)


# Check Primality Functions 
# def is_prime(num):
#     if num<2:
#         return "not a prime"
#     for i in  range (2,num):
#         if num%i==0:
#             return "not a prime"
#     return "a prime"
# y=is_prime(int(input("enter a number: ")))
# print(f'your num is {y}')


# Fibonacci

# def fibonacci():
#     n=int(input("enter a number: "))
#     if n <= 0:
#         return []
#     elif n == 1:
#         return [1]
#     elif n == 2:
#         return [1, 1]
#     elif n > 2:
#         fib = [1,1]
#         i = 1
#         while i < (n - 1):
#             fib.append(fib[i] + fib[i-1])
#             i += 1
#     return fib
# print(fibonacci())
# input()

# Movie Ticket Pricing Exercise

movie = int(input("select a movie: 1.KGF  2.salaar\nenter the respective number: "))

if movie not in (1, 2):
    print("enter valid number")
else:
    no_people = int(input("enter number of persons (max of 4): "))

    if no_people < 1 or no_people > 4:
        print("maximum of only 4 numbers")
    else:
        total = 0

        for person in range(1, no_people + 1):
            age = int(input(f"enter the age of person {person}: "))

            if age < 5:
                price = 0
            elif age >= 60:
                price = 120
            else:
                price = 200

            total += price

        print(f"amount: {total}")