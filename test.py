# print("hello World")


####################### 15 june 2026 ########################

######## Q1. What is Python? Write any four features.

# Answer:
# Python is a high-level, interpreted, general-purpose programming language. It is easy to learn and widely used for web development, data science, AI, automation, etc.

# Four features of Python:

# Easy and simple syntax
# Interpreted language
# Dynamically typed
# Supports Object-Oriented Programming (OOP)

######## Q2. What is the difference between single-line comments and multi-line comments in Python? Give examples.

# Answer:
# # This is a single-line comment
# print("Hello")

# This is a multi-line comment
# print("Hello")

# ####### Q3. What is a variable in Python? Write a program to create variables for your name, age, and city and print them.

# Answer:
# A variable is a name used to store data in a program
# name = "Himanshi"
# age = 18
# city = "Delhi"

# print(name)
# print(age)
# print(city)

# #######Q4. Explain the following Python data types with examples: int, float, string, and boolean.

# 1. Integer (int)
# Stores whole numbers.
# age = 18

# 2. Float (float)
# Stores decimal numbers.
# marks = 85.5

# 3. String (str)
# Stores text.
# name = "Himanshi"

# 4. Boolean (bool)
# Stores either True or False.
# is_student = True

# ####### Q5. Write a Python program to perform addition, subtraction, multiplication, and division of two numbers using operators.

# a = 20
# b = 5

# print("Addition:", a + b)
# print("Subtraction:", a - b)
# print("Multiplication:", a * b)
# print("Division:", a / b)

# ####### Q6. What is the difference between = and == operators in Python? Explain with examples.

# = Assignment operator
# It is used to assign a value to a variable.
# x = 10
# Here, 10 is assigned to x.

# == Comparison operator
# It is used to compare two values.
# x = 10

# print(x == 10)

# ####### Q7. Write a Python program to take a user's name as input and display a welcome message using string concatenation.

# name = input("Enter your name: ")

# print("Welcome, " + name + "!")
 
# ####### Q8. What are Python strings? Write a program to find the length of a string entered by the user.

# Answer:
# A string is a sequence of characters enclosed in single (' ') or double (" ") quote

# text = input("Enter a string: ")

# print("Length of string:", len(text))

# ####### Q9. What is a list in Python? Create a list of five fruits and display the first and last element.

# fruits = ["Apple", "Mango", "Banana", "Orange", "Grapes"]

# print("First fruit:", fruits[0])
# print("Last fruit:", fruits[-1])

# ####### Q10. Write a Python program that takes marks of three subjects as input and calculates the total and average marks.

# marks1 = float(input("Enter marks of subject 1: "))
# marks2 = float(input("Enter marks of subject 2: "))
# marks3 = float(input("Enter marks of subject 3: "))

# total = marks1 + marks2 + marks3
# average = total / 3

# print("Total marks:", total)
# print("Average marks:", average)








# ##############################

# ####### 1. Even or Odd Number Write a program to check whether a given number is even or odd.

# num = int(input("Enter a number: "))

# if num % 2 == 0:
#     print("The number is Even")
# else:
#     print("The number is Odd")

# ####### 2. Positive, Negative, or Zero Write a program to check whether a number is Positive, Negative, or Zero.

# num = int(input("Enter a number: "))

# if num > 0:
#     print("Positive")
# elif num < 0:
#     print("Negative")
# else:
#     print("Zero")

# ####### 3. Largest of Two Numbers Write a program to find the larger of two numbers entered by the user.

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# if a > b:
#     print("Largest number is:", a)
# elif b > a:
#     print("Largest number is:", b)
# else:
#     print("Both numbers are equal")

# ####### 4. Largest of Three Numbers Write a program to find the largest among three numbers.

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# if a >= b and a >= c:
#     print("Largest number is:", a)
# elif b >= a and b >= c:
#     print("Largest number is:", b)
# else:
#     print("Largest number is:", c)

# ####### 5. Voting Eligibility Write a program to check whether a person is eligible to vote (Age ≥ 18).

# age = int(input("Enter your age: "))

# if age >= 18:
#     print("You are eligible to vote")
# else:
#     print("You are not eligible to vote")

# ####### 6. Write a program to check whether a person is eligible to vote (Age ≥ 18). 6. Grade Calculator Assign grades based on marks: 90-100 = A 80-89 = B 70-79 = C 60-69 = D Below 60 = F

# marks = float(input("Enter your marks: "))

# if marks >= 90 and marks <= 100:
#     print("Grade: A")
# elif marks >= 80:
#     print("Grade: B")
# elif marks >= 70:
#     print("Grade: C")
# elif marks >= 60:
#     print("Grade: D")
# elif marks >= 0:
#     print("Grade: F")
# else:
#     print("Invalid marks")

# ####### 7. Leap Year Checker Write a program to check whether a given year is a leap year or not.

# year = int(input("Enter a year: "))

# if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
#     print("Leap Year")
# else:
#     print("Not a Leap Year")

# ####### Bonus Challenge Create a simple login system using username and password validation.

# correct_username = "admin"
# correct_password = "12345"

# username = input("Enter username: ")
# password = input("Enter password: ")

# if username == correct_username and password == correct_password:
#     print("Login successful!")
# else:
#     print("Invalid username or password")