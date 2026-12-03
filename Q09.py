# Assignment 1, Question 9: Write a program to swap two variables using a temporary variable.

a = int(input("Enter a: "))
b = int(input("Enter b: "))
temp = a
a = b
b = temp
print(f"After swapping: a = {a}, b = {b}")
