def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if not char_count(s):
        return False
    if not letter_check(s):
        return False
    if not number_check(s):
        return False
    if not punctuation(s):
        return False
    return True


def letter_check(s):
    return s[0].isalpha() and s[1].isalpha()


def char_count(s):
    return 2 <= len(s) <= 6


def number_check(s):
    tracker = False

    for char in s:
        if char.isdigit():
            if not tracker:
                tracker = True
                if char == "0":
                    return False
        else:
            if tracker:
                return False

    return True


def punctuation(s):
    for char in s:
        if not char.isalnum():
            return False
    return True


main()
