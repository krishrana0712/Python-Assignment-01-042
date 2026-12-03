# Assignment 1, Question 46: Write a program to accept five subject marks from the user and display their total.

marks = [float(input(f"Subject {i} marks: ")) for i in range(1, 6)]
print("Total marks:", sum(marks))
