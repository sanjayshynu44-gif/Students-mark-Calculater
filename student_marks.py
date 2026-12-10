# Get marks from the user
maths = float(input("Enter Mathematics marks: "))
physics = float(input("Enter Physics marks: "))
chemistry = float(input("Enter Chemistry marks: "))

# Calculate total marks
total = maths + physics + chemistry

# Calculate average marks
average = total / 3

# Assign grade based on average
if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

# Display the results
print("\n===== STUDENT RESULT =====")
print("Mathematics Marks:", maths)
print("Physics Marks:", physics)
print("Chemistry Marks:", chemistry)
print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Grade:", grade)