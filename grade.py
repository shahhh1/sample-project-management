# Grade Calculator Program

# Input: number of subjects
num_subjects = int(input("Enter the number of subjects: "))

# Initialize total marks
total = 0

# Loop to take marks for each subject
for i in range(num_subjects):
    marks = float(input(f"Enter marks for subject {i + 1}: "))
    total += marks

# Calculate average and percentage
average = total / num_subjects
percentage = (total / (num_subjects * 100)) * 100  # assuming each subject is out of 100

# Determine grade
if percentage >= 90:
    grade = 'A+'
elif percentage >= 80:
    grade = 'A'
elif percentage >= 70:
    grade = 'B'
elif percentage >= 60:
    grade = 'C'
elif percentage >= 50:
    grade = 'D'
else:
    grade = 'F'

# Output results
print("\n--- RESULT ---")
print(f"Total Marks: {total:.2f}")
print(f"Average Marks: {average:.2f}")
print(f"Percentage: {percentage:.2f}%")
print(f"Grade: {grade}")
print(f"Grade: {grade}")
