def main():
    fuel()

def fuel():
    while True:
        try:
            var = (input("Fraction: "))
            vlist = var.split("/")
            var1 = int(vlist[0])
            var2 = int(vlist[1])
            result = round((var1 / var2) * 100)
            if result > 100:
                  pass
            else:
                 break
        except (ValueError, ZeroDivisionError):
            pass

    if result <= 1:
        print("E")
    elif 99 <= result <= 100:
        print("F")
    else:
        print(f"{result}%")

main()
