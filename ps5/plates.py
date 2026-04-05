def main():
    plate = input("Plate: ")

    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if len(s) < 2 or len(s) > 6:
        return False

    if not s[0].isalpha() or not s[1].isalpha():
        return False

    for char in s:
        if not char.isalnum():
            return False

    tracker = False

    for char in s:
        if char.isdigit():
            if tracker == False:
                tracker = True
                if char == "0":
                    return False
        else:
            if tracker == True:
                return False

    return True


if __name__ == "__main__":
    main()
