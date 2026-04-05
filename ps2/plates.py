def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    if length(s) == True:
        if letter(s) == True:
            if other(s) == True:
                if num(s) == True:
                    return True
    else:
        return False

def letter(l):
    lst = list(l)
    if lst[0].isalpha() and lst[1].isalpha():
        return True
    else:
        return False

def length(l):
    if 2 <= len(l) <= 6:
        return True
    else:
        return False

def num(n):
    lst = list(n)
    i = 2
    digits_start = False
    for i in range(2, len(lst)):
        if lst[i].isdigit():
            if not digits_start:
                if lst[i] == '0':
                    return False
                digits_start = True
        elif digits_start:
            return False
    return True

def other(o):
    if " " in o or "." in o or "," in o or "_" in o:
        return False
    else:
        return True

if __name__ == "__main__":
    main()
