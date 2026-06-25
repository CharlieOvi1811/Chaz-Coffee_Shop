#Greet customer
print("Welcome to Chaz CoffeeShop")

# Coffee menu 
menu = "Coffee Latte, Cappuccino, American, Expresso, Frappuccino"

# Price mapping for easy lookup inside the loop
menu_prices = {
    "Frappuccino": 13,
    "American": 3,
    "Coffee Latte": 6,
    "Cappuccino": 8,
    "Expresso": 9
}

#Gather customers name
name = input("what is your name?\n")

# evil status (NESTED IFS) or and logical operators applied 
if name == "Monica" or name == "Jacky" or name == "Loki":
     evil_status = input("are you evil?\n")
     good_deeds = int(input("How many Good Deeds have you done today?\n"))
     if evil_status == "yes" and good_deeds < 4:
          print("You are not Welcome Here! " + name + "\nGet out!!\n")
          exit()
     else:
          print("\nWelcome to CoffeeShop\n")

# Initialize variables to track totals across multiple loop cycles
subtotal = 0
total_quantity = 0
keep_ordering = "yes"

# --- THE ORDERING LOOP ---
while keep_ordering.lower() == "yes":
     
     # Ask customer what they like to order
     order = input(name + ", What would you like to order? here is our menu.\n" + menu + "\n")
     
     # Validate if the item is on the menu
     if order not in menu_prices:
          print("Sorry we are not serving that today.\n")
          continue  # Restart the loop cycle to let them pick a valid item

     # Ask how many coffees
     quantity = int(input(f"\nHow many {order} Coffees would you like?\n"))
     
     # Whipped Cream Input for Coffee Latte
     if order == "Coffee Latte":
          Whipped_Cream = input("Would you like Whipped Cream with that?\n")
          if Whipped_Cream == "yes":
               print("Great!! Choice!")
          elif Whipped_Cream == "no":
               print("That's Weird!, but its your choice Dude!\n")

     # Calculate cost for this specific item batch and add it to subtotal
     item_price = menu_prices[order]
     subtotal += item_price * quantity
     total_quantity += quantity  # Keep track of total items for wait time

     # Ask if they want to keep going
     keep_ordering = input("\nWould you like to order anything else? (yes/no)\n")

# --- FINAL CALCULATIONS (Outside the Loop) ---
tax_rate = 0.2
service_fee_rate = 0.10

tax_amount = subtotal * tax_rate
service_fee_amount = subtotal * service_fee_rate
grand_total = subtotal + tax_amount + service_fee_amount

# Thank the customer and provide the receipt breakdown
print("\n--- RECEIPT ---")
print(f"Subtotal:       ${subtotal:.2f}")
print(f"Tax (2%):       ${tax_amount:.2f}")
print(f"Service (10%):  ${service_fee_amount:.2f}")
print(f"Grand Total:    ${grand_total:.2f}")
print("---------------\n")

# Determine the waiting time based on total quantity
if total_quantity >= 5:
    wait_time = "10 minutes"
else:
    wait_time = "less than 5 minutes"

# Advised the customer that order will be ready
print(f"Thank you!! for your Order, {name}. We'll have your coffee ready in {wait_time}.\n")