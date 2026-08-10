# Student Academic Performance Analyzer
name = input("Enter Student Name: ")
usn = input("Enter USN: ")

mark1 = float(input("Enter Marks in Subject 1: "))
mark2 = float(input("Enter Marks in Subject 2: "))
mark3 = float(input("Enter Marks in Subject 3: "))
mark4 = float(input("Enter Marks in Subject 4: "))
mark5 = float(input("Enter Marks in Subject 5: "))

total = mark1 + mark2 + mark3 + mark4 + mark5
percentage = total / 5
avg = total / 5

if percentage >= 90:
    grade = "O"
elif percentage >= 80:
    grade = "A+"
elif percentage >= 70:
    grade = "A"
elif percentage >= 60:
    grade = "B"
elif percentage >= 50:
    grade = "C"
else:
    grade = "RA"

print("\n------ Student Report ------")
print(f"Student Name : {name}")
print(f"USN          : {usn}")

print(f"Subject 1 : {mark1}")
print(f"Subject 2 : {mark2}")
print(f"Subject 3 : {mark3}")
print(f"Subject 4 : {mark4}")
print(f"Subject 5 : {mark5}")

print(f"Percentage: {percentage:.2f}%")
print(f"Average: {avg:.2f}")
print(f"Grade: {grade}")
