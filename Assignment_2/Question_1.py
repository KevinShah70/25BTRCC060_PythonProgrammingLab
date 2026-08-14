names = ["Arun", "Bala", "Charan", "Divya", "Esha"]
marks = [85, 72, 38, 105, 91]

count = 0

for number, (name, mark) in enumerate(zip(names, marks), 1):

    if mark < 0 or mark > 100:
        print("Invalid marks for", name, "- Skipped")
        continue

    if mark >= 80:
        result = "Excellent"
    elif mark >= 60:
        result = "Good"
    elif mark >= 40:
        result = "Average"
    else:
        result = "Fail"

    print(number, name, "-", mark, "-", result)
    count = count + 1

print("Total Valid Students:", count)
