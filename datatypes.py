# Variables and data types

shop_name = "Mama Njeri's Kiosk"  # string

items_sold = 42 # integer

price_per_item = 35.5  # float

is_open = True # boolean



print(type(shop_name), type(items_sold), type(price_per_item), type(is_open))

children = input("How many children do you have? ")
balance = input("Enter your account balance: ")
balance = float(balance) + 500 * int(children) # convert string to float and integer, then perform arithmetic operation
print(f"Your updated account balance is: {balance}")