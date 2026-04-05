def main():
    x = input("Input: ")
    print(f"Output: {shorten(x)}")

def shorten(n):
    for i in n:
        if i in {"a", "A", "e", "E", "i", "I", "o", "O", "u", "U"}:
            n = n.replace(i, "")
    return n

if __name__ == "__main__":
    main()
