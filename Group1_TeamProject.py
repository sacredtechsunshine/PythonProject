"""
File: Group1_TeamProject.py 
For: CS307 - Python Programming
Assignment: Team Project
Authors: Julian Loyacano, Josh Duce, Amariah Rogers
Work Products: Everyone - Initial Planning, Planning of IPO, Creating Code, and Testing
Created: 2026-01-19
Last Modified: 2026-04-22
Version: 1.0
Description of Application Goals:
    Takes a customer's order.
    Checks previous orders.
    Verifies ingredients (stock + expiration).
    Checks dietary restrictions.
    Prepares and cooks the food.

AI Usage Statement:
AI and GPT products were reviewed as part of the development of this product to improve understanding of concepts and syntax.
The IDE's Autocomplete was enabled in the IDE during the development of the code and provided some assistance in clarify syntax requirements.
AI/Generative AI products were not pasted into this file, but were used to assist in understanding, code generation, and formatting. 
All code was reviewed and modified by the author to ensure accuracy,ownership, and relevance to the project.
"""

# LIBRARIES
# Used for date checking 
from datetime import datetime

# MENU 
# Includes prices for each item
menu = {
    "burger": 5.00,
    "fries": 2.50,
    "drink": 1.75,
    "chicken sandwich": 6.00
}

# INVENTORY SYSTEM
# Tracks ingredient stock + expiration dates
inventory = {
    "bun": {"stock": 10, "expires": "2026-04-30"},
    "beef patty": {"stock": 10, "expires": "2026-04-25"},
    "chicken": {"stock": 8, "expires": "2026-04-24"},
    "potato": {"stock": 15, "expires": "2026-05-01"},
    "soda syrup": {"stock": 20, "expires": "2026-06-01"}
}

# RECIPES
# Defines what ingredients each item needs
recipes = {
    "burger": ["bun", "beef patty"],
    "fries": ["potato"],
    "drink": ["soda syrup"],
    "chicken sandwich": ["bun", "chicken"]
}

# PREVIOUS ORDERS STORAGE
# Used to check if an order is already being processed
previous_orders = []

# Keeps asking until the user enters a valid menu item or 'done'
def get_valid_menu_choice():
    while True:
        choice = input("\nEnter an item to order (or type 'done' to finish): ").strip().lower()

        if choice == "done":
            return choice

        if choice in menu:
            return choice

        print("Invalid item. Please choose something from the menu.")

# Keeps asking until the user enters a valid dietary restriction
def get_valid_dietary():
    while True:
        dietary = input("\nAny dietary restrictions? (vegetarian/none): ").strip().lower()

        if dietary in ["vegetarian", "none"]:
            return dietary

        print("Invalid input. Please type 'vegetarian' or 'none'.")

# FUNCTION TO CHECK DIETARY RESTRICTIONS
# Currently only supports vegetarian restriction
def check_dietary(order, dietary):
    if dietary == "vegetarian":
        for item in order:
            if item in ["burger", "chicken sandwich"]:
                print(f"{item} does NOT meet vegetarian requirements.")
                return False
    return True

# FUNCTION TO CHECK INGREDIENTS
# Ensures Ingredients are in stock and not expired
def check_ingredients(order):
    today = datetime.now().date()

    for item in order:
        for ingredient in recipes[item]:
            data = inventory[ingredient]

            # Check if ingredient is in stock
            if data["stock"] <= 0:
                print(f"Out of {ingredient}!")
                return False

            # Check expiration date
            exp_date = datetime.strptime(data["expires"], "%Y-%m-%d").date()
            if exp_date < today:
                print(f"{ingredient} is expired!")
                return False
    return True

# FUNCTION TO COOK FOOD
# Simulates food preparation to portion ingredients, use correct cooking method, and deduct inventory
def cook_food(order):
    print("\nSending order to the kitchen...")

    prepared_items = []

    for item in order:

        # Step 1: Portioning
        print(f"\nPortioning ingredients for {item}...")

        # Step 2: Cooking method based on item
        if item == "burger":
            print("Grilling the burger...")
        elif item == "chicken sandwich":
            print("Frying the chicken...")
        elif item == "fries":
            print("Deep frying the fries...")
        elif item == "drink":
            print("Pouring the drink...")

        # Step 3: Deduct ingredients from inventory
        for ingredient in recipes[item]:
            inventory[ingredient]["stock"] -= 1

        prepared_items.append(f"Ready {item}")

    print("\nAll items are ready!")
    return prepared_items

# FUNCTION TO TAKE CUSTOMER ORDER
# Handles the full ordering process to display menu, take order, and show total
def take_order():
    # Check if previous orders exist
    if previous_orders:
        print("Please wait, we are still processing previous orders.")
        return []

    order = []

    # We chose Whataburger, but this can be changed for the restaurant name
    print("Welcome to Whataburger!")
    print("Menu:")

    # Display menu items
    for item, price in menu.items():
        print(f"- {item.title()} : ${price:.2f}")

    # Ask for dietary restrictions
    dietary = input("\nAny dietary restrictions? (vegetarian/none): ").lower()

    # Get validated dietary input
    dietary = get_valid_dietary()

    # Take order input loop
    while True:
        # Get validated menu input
        choice = get_valid_menu_choice()

        if choice == "done":
            break

        elif choice in menu:
            order.append(choice)
            print(f"{choice.title()} added to your order.")

            # Show current order and running total
            print("\nCurrent Order:")
            total_so_far = 0

            for item in order:
                print(f"- {item.title()}")
                total_so_far += menu[item]

            print(f"Running Total: ${total_so_far:.2f}")

        else:
            print("Item not on menu. Try again.")

    # If no items ordered
    if not order:
        print("\nYou didn't order anything.")
        return []

    # Final total calculation
    total = sum(menu[item] for item in order)

    print("\nFinal Order:", ", ".join(order))
    print(f"Total: ${total:.2f}")

    # PREPPING STAGE CHECKS
    # Check dietary restrictions
    if not check_dietary(order, dietary):
        print("Order cannot be completed due to dietary restrictions.")
        return []

    # Check ingredient availability and expiration
    if not check_ingredients(order):
        print("Order cannot be completed due to ingredient issues.")
        return []

    # COOKING STAGE
    cooked_order = cook_food(order)

    print("\nYour food will be delivered shortly!")

    # Save order to previous orders list
    previous_orders.append(order)

    return cooked_order


# MAIN PROGRAM
final_order = take_order()

# Display final prepared items
print("\nFinal prepared order:")
for item in final_order:
    print("-", item)