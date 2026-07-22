# print("Welcome to Python")
# print("Python is easy to learn!")
# # This is a comment. Python will not run this file
# if 5 > 2:
#     print("Five is greater than two")

# name = "Siddiq"
# print(name)

# a = 10; b = 3
# print("Addition:", a+b)
# print("Subtraction:", a-b)

# Input the mark
mark = int(input("Enter the mark (0-100): "))

# Determine the grade
if 90 <= mark <= 100:
    grade = "A"
elif 80 <= mark <= 89:
    grade = "B"
elif 70 <= mark <= 79:
    grade = "C"
elif 60 <= mark <= 69:
    grade = "D"
elif 0 <= mark < 60:
    grade = "E"
else:
    grade = "Invalid mark"

# Display the result
print("Mark:", mark ,"-> Grade:", grade)