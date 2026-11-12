# Control flow in Python

# 1. if / elif / else
age = int(input("Enter your age: "))

if age < 18:
    print("You are a minor.")
elif age >= 18 and age < 60:
    print("You are an adult.")
else:
    print("You are a senior citizen.")

# 2. Nested conditions
marks = int(input("Enter your exam marks: "))

if marks >= 0:
    if marks >= 80:
        print("Grade: A")
    elif marks >= 70:
        print("Grade: B")
    elif marks >= 60:
        print("Grade: C")
    elif marks >= 50:
        print("Grade: D")
    else:
        print("Grade: E")
else:
    print("Invalid marks entered.")

# 3. while loop
count = 1
while count <= 5:
    print(f"Count is {count}")
    count += 1

# 4. for loop with break and continue
for number in range(1, 11):
    if number == 5:
        continue
    if number == 8:
        break
    print(number)