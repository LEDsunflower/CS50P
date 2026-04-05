x = input("camelCase: ")
x2 = ""
for char in x:
    if char.isupper():
        x2 += '_' + char
    else:
        x2 += char

x2 = x2.lower()
print(f"snake_case: {x2}")


