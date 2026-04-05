"""
name = input("What's the name? ")

file = open("test.txt", "a")
file.write(f"{name}\n")
file.close()

names = []

with open("text.txt") as file:
    for line in file:
        names.append(line.rstrip())

for name in sorted(names):
    print(f"The name is: {name}")
"""
with open("test.csv", "r") as file:
    for line in file:
        row, row1 = line.rstrip().split(",")
        print(f"{row} is {row1})

