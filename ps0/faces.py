def main():
    var = input()
    convert(var)

def convert(x):
    new_var = x.replace(":)", "🙂")
    new_new_var = new_var.replace(":(", "🙁")
    print(f"{new_new_var}")

main()

