def main():
    x = input("Input: ")
    print(f"Output: {omit(x)}")

def omit(n):
    for i in n:
        if i in {"a", "A", "e", "E", "i", "I", "o", "O", "u", "U"}:
            n = n.replace(i, "")
    return n

main()
