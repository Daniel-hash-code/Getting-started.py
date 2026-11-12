# 1. List
my_list = [1, 2, 3, 4, '5', True, 6.7]
print(f"My list: {my_list}")
print(f"Type of datastructure: {type(my_list)}")
print(my_list[2])  # Accessing the third element
my_list.append(8)  # Adding an element to the list
print(f"My list after appending: {my_list}")
my_list.extend([9, 10])  # Extending the list with another list
print(f"My list after extending: {my_list}")
my_list.remove('5')  # Removing an element from the list
print(f"My list after removing '5': {my_list}")

print(f"Length of my_list: {len(my_list)}")  # Getting the length of the list
print(min(my_list))  # Getting the minimum value in the list
print(max(my_list))  # Getting the maximum value in the list

matrix = [[1, 2, 3], 
          [4, 5, 6], 
          [7, 8, 9]]
print(f"Matrix: {matrix}")
print(f"First row: {matrix[0]}")
print(f"Element at row 2, column 3: {matrix[2][2]}")


# 2. Tuple
my_tuple = (1, 2, 3, 4, '5', True, 6.7)
print(f"My tuple: {my_tuple}")
print(f"Type of datastructure: {type(my_tuple)}")
print(f"Element at index 2: {my_tuple[2]}")  # Accessing the third element
print(f"Length of my_tuple: {len(my_tuple)}")  # Getting the length of the tuple


# 3. Dictionary
my_dict = {
    'name': 'Daniel',
    'age': 25,
    'is_student': True,
    'grades': [85, 90, 78]
}
print(f"My dictionary: {my_dict}")
print(f"Type of datastructure: {type(my_dict)}")
print(f"Name: {my_dict['name']}")
print(f"Age: {my_dict['age']}")
print(f"Is Student: {my_dict['is_student']}")


# 4. Set
my_set = {1, 2, 3, 4, '5', True, 6.7}
print(f"My set: {my_set}")
print(f"Type of datastructure: {type(my_set)}")
print(f"Length of my_set: {len(my_set)}")  # Getting the length of the set