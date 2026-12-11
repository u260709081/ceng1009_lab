def add_fruit(inventory, fruit, quantity=0):
    if fruit not in inventory:
        inventory[fruit] = 0
    inventory[fruit] += quantity

# Create a new empty inventory
new_inventory = {}
# Add 10 strawberries
add_fruit(new_inventory, 'strawberries', 10)
# Test that 'strawberries' is in the inventory
print('strawberries' in new_inventory) # Expected: True
# Test that the quantity of strawberries is 10
print(new_inventory['strawberries']) # Expected: 10
# Add 25 more strawberries
add_fruit(new_inventory, 'strawberries', 25)
# Test that the quantity of strawberries is now 35 (10 + 25)
print(new_inventory['strawberries']) # Expected: 35
# Add a fruit with no quantity (defaults to 0)
add_fruit(new_inventory, 'bananas')
# Test that 'bananas' has quantity 0
print(new_inventory['bananas']) # Expected: 0