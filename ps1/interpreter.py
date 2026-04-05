var = input("Expression: ")
lst = var.split()
lst[0] = int(lst[0])
lst[2] = int(lst[2])
if "+" in lst:
    z = float(lst[0] + lst[2])
elif "-" in lst:
    z = float(lst[0] - lst[2])
elif "*" in lst:
    z = float(lst[0] * lst[2])
else:
    z = float(lst[0] / lst[2])
print(f"{z}")




