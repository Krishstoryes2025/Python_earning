
# Student Marks Calculator
# My first Python project

print("===== STUDENT MARKS CALCULATOR =====")

name = input("Enter student name: ")

# Enter marks for five subjects
english = float(input("Enter English marks: "))
maths = float(input("Enter Maths marks: "))
science = float(input("Enter Science marks: "))
computer = float(input("Enter Computer marks: "))
history = float(input("Enter History marks: "))

# Calculate total and percentage
total = english + maths + science + computer + history
percentage = total / 5

# Display result
print("\n===== STUDENT RESULT =====")
print("Student Name:", name)
print("Total Marks:", total, "/ 500")
print("Percentage:", percentage, "%")

if all(0 <= mark <= 100 for mark in
       [english, maths, science, computer, history]):
    if percentage >= 40:
        print("Result: PASS")
    else:
        print("Result: FAIL")
else:
    print("Please enter marks between 0 and 100.")
