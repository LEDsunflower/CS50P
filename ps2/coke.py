def main():
    machine()

def machine():
    change = 50
    print("Amount Due: 50")
    while change > 0:
        i = int(input("Insert Coin: "))
        if i == 5 or i == 10 or i == 25:
            change -= i
            print(f"Amount Due: {change}")
        else:
            print(f"Amount Due: {change}")
    if change == 0 :
        print(f"Change Owed: {change}")
    if change < 0:
        change = change * (-1)
        print(f"Change Owed: {change}")

if __name__ == "__main__":
    main()



