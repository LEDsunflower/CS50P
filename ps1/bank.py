var = (input("Greeting: ")).strip().lower()
if var.startswith("hello"):
    print("$0")
elif var.startswith("h"):
    print("$20")
else:
    print("$100")
