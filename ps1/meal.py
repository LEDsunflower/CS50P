def main():
    var = input("What time is it? ")
    var = convert(var)
    if 7 <= var <= 8:
        print("breakfast time")
    elif 12.0 <= var <= 13.0:
        print("lunch time")
    elif 18.0 <= var <= 19.0:
        print("dinner time")

def convert(time):
    lst = time.split(":")
    lst[0] = float(lst[0])
    lst[1] = float(lst[1]) / 60
    time = lst[0] + lst[1]
    return time

if __name__ == "__main__":
    main()
