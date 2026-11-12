# Comparison operators
henry_balance = 56
angela_balance = 100
result = (henry_balance == angela_balance)
print(f"Are Henry's and Angela's balances equal? {result}")
result = (henry_balance != angela_balance)
print(f"Are Henry's and Angela's balances different? {result}")
result = (henry_balance > angela_balance)
print(f"Does Henry have more money than Angela? {result}")
result = (henry_balance < angela_balance)
print(f"Does Henry have less money than Angela? {result}")
result = (henry_balance >= angela_balance)
print(f"Does Henry have more or equal money than Angela? {result}")
result = (henry_balance <= angela_balance)
print(f"Does Henry have less or equal money than Angela? {result}\n")

# Logical operators [and(&&), or(||), not(!)]
result = (henry_balance > 50) and (angela_balance > 50)
print(f"Do both Henry and Angela have more than 50? {result}")
result = (henry_balance > 50) or (angela_balance > 50)
print(f"Does either Henry or Angela have more than 50? {result}")
result = not (henry_balance > 50)
print(f"Is Henry not rich? {result}")

# conditional statements
if henry_balance > angela_balance:
    print("Henry has more money than Angela.")
elif henry_balance < angela_balance:
    print("Angela has more money than Henry.")
else:
    print("Henry and Angela have the same amount of money.")

    