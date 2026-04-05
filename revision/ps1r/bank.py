def main():
    x = input("Greeting: ")
    x = x.lower().replace(" ","")
    if x == 'hello' or 'hello' in x:
        print("$0")
    elif x[0] == "h":
        print("$20")
    else:
        print("$100")

main()
