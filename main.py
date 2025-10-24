#define the menu of restaurant

menu = {
    'Pizza': 70,
    'Pasta': 90,
    'Burger': 60,
    'Coffe': 100,
    'Garlic Bread': 110
}

#Greet
print("Welcome to MKC Restaurant")
print("The menu of our restaurant is: ")
print("Pizza: Rs70\nPasta: Rs90\nBurger: Rs60\nCoffe: Rs100\nGarlic Bread: Rs110")

order_total = 0


item_1 = input("Enter the name of the item you want to order = ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"Your item {item_1} has been added to your order")

else:
    print(f"Ordered item {item_1} is not available currently")

another_order = input("Do you want to add another item in your order ?  (Yes/No) ")
if another_order == "Yes":
    item_2 = input("Enter the name of your another item: ")
    if item_2 in menu:
        order_total +=menu[item_2]
        print(f"Your item {item_2} has been added to order ")
    else:
        print(f"Ordered item {item_2} is currently unavailable")

print(f"The total amount of items to pay is {order_total}")
    