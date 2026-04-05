'''while True:
    try:
        x = int(input("What's x? "))
    except ValueError:
        pass
    else:
        break
print(x)

emoji = ":>"

def main():
    greet(input("What's popping g? "))
    global emoji
    emoji = "T-T"
    greet("Nothing much ")

def greet(str):
    print(str + ' ' + emoji)

main()
def main():
    dictionary = {"name":"NASA", "distance":"67"}

def spacereport(space):
    return f"""
===============================
 name: {space["name"]}
 distance: {space["distance"]} AU
===============================
"""
main() '''

WORDS = {"PAIR": 4, "HAIR": 4, "CHAIR": 5, "GRAPHIC": 7}

def main():
    print("Welcome to Spelling Bee!")
    print("Your letters are: A I P C R H G")

    while len(WORDS) > 0:
        print(f"{len(WORDS)} words left!")
        guess = input("Guess a word: ")

        if guess in WORDS.keys():
            if guess == "GRAPHIC":
                WORDS.clear()
                print("Congrats, you've won the game!")
            else:
                points = WORDS.pop(guess)
                print(f"Good job! You scored {points} points.")

    print("That's the game!")

main()

words = get_words("address.txt")
lower_words = [word.lower() for word in words if len(word) > 2]

counts = {word: lower_words.count(word) for word in lower_words}

