def main():
    print(f"Amount Due: 50")
    change()

def change():
    x = 50
    while x > 0:
        n = int(input("Insert Coin: "))
        if n ==  5 or n == 10 or n == 25:
            x -= n
        if x > 0:
            print(f"Amount Due: {x}")
        else:
            print(f"Change Owed: {-x}")

main()







