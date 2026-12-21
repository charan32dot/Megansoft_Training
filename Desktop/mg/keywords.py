# ASSIGNMENT 1 – KEYWORDS AND VARIABLES

# 1. PYTHON KEYWORDS

# Keywords are reserved words with predefined meanings.
# They cannot be used as variable or function names.

# Predefined keywords are:
# if, else, elif, True, False, None, and, or, not,
# for, while, break, continue, pass, in, is,
# def, return, class, import, from, try, except

# Invalid usage of keywords:
# if = "Movie"
# for = 10
# class = "Python"

# Valid usage of variables instead of keywords:

movie_name = "Avengers"
ticket_count = 5
class_name = "Python Training"

if ticket_count > 0:
    print("Movie:", movie_name)
    print("Tickets:", ticket_count)
    print("Class:", class_name)

# 2. PYTHON VARIABLES

# DO'S:
# 1. Start with a letter or underscore.
# 2. Use letters, numbers and underscores.
# 3. Use meaningful variable names.
# 4. Variables are case-sensitive.

# DON'TS:
# 1. Do not start with numbers.
# 2. Do not use spaces.
# 3. Do not use hyphens or special characters except underscore.
# 4. Do not use reserved keywords.

# Valid variable names:

student_name = "Charan"
student_age = 21
student_marks = 85
_data = 100
data1 = 200

print(student_name)
print(student_age)
print(student_marks)
print(_data)
print(data1)

# Invalid variable names:
# 1student = "Charan"
# student name = "Charan"
# student-age = 21
# student@name = "Charan"
# if = 10

# Case sensitivity:

name = "Charan"
Name = "Sai"
NAME = "Kumar"

print(name)
print(Name)
print(NAME)

# PRACTICAL EXAMPLE – MOVIE TICKET BOOKING

movie_tickets = int(input("Enter number of tickets: "))
popcorn = int(input("Enter number of popcorn: "))
drinks = int(input("Enter number of drinks: "))

ticket_price = 250
popcorn_price = 100
drink_price = 80

total = (movie_tickets * ticket_price) + (popcorn * popcorn_price) + (drinks * drink_price)

print("Movie Ticket Cost:", movie_tickets * ticket_price)
print("Popcorn Cost:", popcorn * popcorn_price)
print("Drinks Cost:", drinks * drink_price)
print("Total Amount:", total)