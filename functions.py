def greetings(name):
    print(f"Hello {name}, welcome to the app.")

def student(name,age,course):
    print(f"Student Name: {name}")
    print(f"Age: {age}")
    print(f"Course: {course}")

def sum(a,b):
    return a+b
result = sum(5, 10)

def multiply(a,b):
    return a*b
product = multiply(5, 10)
    
greetings("Alice")
student("John", 20, "Computer Science")
student("Mary", 22, "Information Technology")
print(f"The sum of 5 and 10 is: {result}")
print(f"The product of 5 and 10 is: {product}")