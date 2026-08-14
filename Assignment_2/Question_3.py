names = ["Anu", "Bharath", "Chitra", "Deepak", "Farah"]
attendance = [92, 68, 85, 45, 78]
marks = [88, 55, 76, 32, 91]

count = 0

for number, (name, attend, mark) in enumerate(zip(names, attendance, marks), 1):

    if attend < 0 or attend > 100 or mark < 0 or mark > 100:
        continue

    if attend >= 75:

        if mark >= 80:
            result = "Distinction"
        elif mark >= 60:
            result = "First Class"
        elif mark >= 40:
            result = "Pass"
        else:
            result = "Fail"

        print(number, name, "- Attendance:", attend, "% - Marks:", mark, "-", result)
        count = count + 1

    else:
        print(number, name, "- Attendance:", attend, "% - Not Eligible")

print("Total Eligible Students:", count)
