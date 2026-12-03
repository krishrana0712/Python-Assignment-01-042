# Assignment 1, Question 12: Write a program to calculate the area and circumference of a circle.

import math
r = float(input("Enter radius: "))
print(f"Area: {math.pi * r ** 2:.2f}")
print(f"Circumference: {2 * math.pi * r:.2f}")
