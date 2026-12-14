# 
# Cozy Cup Restaurant Ordering System

# Define restaurant menu

# Cozy Cup Restaurant Ordering System

menu = {
    'pizza': 80,
    'pasta': 60,
    'burger': 40,
    'sandwich': 45,
    'coffee': 20,
    'cold coffee': 35,
    'tea': 15,
    'french fries': 50,
    'ice cream': 60,
    'milkshake': 70,
    'cold drink': 30
}

# Display restaurant name and menu
print("Welcome to Cozy Cup!")
print("\nHere is our menu:")

for item, price in menu.items():
    print(f"{item}: Rs {price}")

# Initialize total amount
order_total = 0

# First item
item_1 = input("\nEnter the name of item you want to order = ").lower().strip()

if item_1 in menu:
    order_total += menu[item_1]
    print(f"Your item {item_1} is added to your order.")
else:
    print(f"Sorry, {item_1} is not available in our menu.")

# Ask for second item
another_order = input("\nDo you want to order another item? (yes/no) = ").lower().strip()

if another_order == "yes":

    item_2 = input("Enter the name of second item = ").lower().strip()

    if item_2 in menu:
        order_total += menu[item_2]
        print(f"Your item {item_2} is added to your order.")
    else:
        print(f"Sorry, {item_2} is not available!")

    # Ask for third item
    another_order = input("\nDo you want to order a third item? (yes/no) = ").lower().strip()

    if another_order == "yes":

        item_3 = input("Enter the name of third item = ").lower().strip()

        if item_3 in menu:
            order_total += menu[item_3]
            print(f"Your item {item_3} is added to your order.")
        else:
            print(f"Sorry, {item_3} is not available!")

# Display total bill
print("\n----------------------------")
print(f"Your total amount to pay is Rs {order_total}")
print("----------------------------")

print("Thank you for ordering from Cozy Cup!")
print("Have a nice day!")

