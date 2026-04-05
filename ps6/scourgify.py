import sys
import csv

def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    try:
        with open(sys.argv[1], "r") as file:
            reader = csv.DictReader(file)

            with open(sys.argv[2], "w", newline="") as newfile:
                writer = csv.DictWriter(newfile, fieldnames=["first", "last", "house"])
                writer.writeheader()

                for row in reader:
                    last, first = row["name"].split(", ")
                    house = row["house"]

                    writer.writerow({
                        "first": first,
                        "last": last,
                        "house": house
                    })

    except FileNotFoundError:
        sys.exit(f"Could not read {sys.argv[1]}")


main()
