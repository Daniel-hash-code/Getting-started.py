# 1. while loop
number = int(input("Enter a number: "))
fruits = input("Enter a list of fruits separated by commas: ").split(", ")
while number < 10:
    print(f"{number} is less than 10")
    number += 1

# 2. for loop
for i in range(5):
    print(f"This is iteration number {i}")

for x in fruits:
    print(f"Fruit: {x}")
    if x == 'banana':
        print("Found a banana!")
        break