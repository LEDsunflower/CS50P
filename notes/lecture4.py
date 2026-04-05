''' import random

x = random.choice(["Eenie", "Minie", "Miney", "Moo"])
print(x)

y = random.randint(6,67)
print(y)

list = ["Ernie", "Ernier", "Ernest"]
random.shuffle(list)
for sigma in list:
    print(sigma) '''

import sys

if len(sys.argv) != 3:
    sys.exit("Not the correct arguments!")

for arg in sys.argv[1:]:
    print("Hello, your namie is," , arg)



