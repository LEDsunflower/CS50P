def main():
    ipt = input("Input: ")
    print(vowel(ipt))

def vowel(s):
    list = ["a", "A", "e", "E", "i", "I", "o", "O", "u", "U"]
    for i in list:
        s = s.replace(i, "")
    return s

if __name__ == "__main__":
    main()
