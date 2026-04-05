def main():
    camel = input("camelCase: ")
    print(snake_case(camel))

def snake_case(s):
    lst = list(s)
    i = 0
    while i < len(lst):
        if lst[i].isupper() == True:
            lst[i] = "_" + lst[i].lower()
        i += 1
    return "".join(lst)

if __name__ == "__main__":
    main()

