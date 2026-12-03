# Assignment 1, Question 10: Write a program to swap two variables without using a temporary variable.

a = int(input("Enter a: "))
b = int(input("Enter b: "))
a, b = b, a
print(f"After swapping: a = {a}, b = {b}")
