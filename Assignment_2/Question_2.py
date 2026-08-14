num = int(input("Enter number of consumers: "))

for i in range(num):
    name = input("Enter consumer name: ")
    units = int(input("Enter units: "))

    if units < 0:
        print("Invalid units for", name)
        continue

    if units == 0:
        print("0 units entered. End!")
        break

    if units <= 100:
        bill = units * 2
    elif units <= 200:
        bill = units * 3
    elif units <= 300:
        bill = units * 5
    else:
        bill = units * 7

    print(name, "-", units, "units - Bill:", bill)
    