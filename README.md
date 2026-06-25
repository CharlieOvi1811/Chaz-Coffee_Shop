# ☕ CoffeeShop Order System

A beginner-friendly Python console application that simulates a coffee shop ordering experience. It greets customers, displays a menu, collects orders in a loop, and prints a full receipt with tax and service fee.

---

## Features

- Personalized customer greeting by name
- VIP / "evil status" gate for specific customers (nested conditionals demo)
- Interactive menu ordering loop with input validation
- Optional whipped cream add-on for Coffee Latte orders
- Running subtotal across multiple orders
- Automatic tax (20%) and service fee (10%) calculation
- Estimated wait time based on total quantity ordered

---

## Menu & Prices

| Item          | Price  |
|---------------|--------|
| American      | $3.00  |
| Coffee Latte  | $6.00  |
| Cappuccino    | $8.00  |
| Expresso      | $9.00  |
| Frappuccino   | $13.00 |

---

## How to Run

**Requirements:** Python 3.x (no external libraries needed)

```bash
python coffeeshop.py
```

---

## Example Session

```
Welcome to coffeeshop
what is your name?
> Alex

Alex, What would you like to order? here is our menu.
Coffee Latte, Cappuccino, American, Expresso, Frappuccino
> Coffee Latte

How many Coffee Latte Coffees would you like?
> 2
Would you like Whipped Cream with that?
> yes
Great!! Choice!

Would you like to order anything else? (yes/no)
> no

--- RECEIPT ---
Subtotal:       $12.00
Tax (2%):       $2.40
Service (10%):  $1.20
Grand Total:    $15.60
---------------

Thank you!! for your Order, Alex. We'll have your coffee ready in less than 5 minutes.
```

---

## Code Concepts Demonstrated

| Concept | Where Used |
|---|---|
| `print()` / `input()` | Greeting, prompts throughout |
| Variables & f-strings | Name, prices, receipt output |
| Dictionary | `menu_prices` for O(1) price lookup |
| `if / elif / else` | Evil status check, whipped cream choice |
| `or` / `and` operators | Multi-name check, evil + good deeds combo |
| `while` loop | Ordering loop with `continue` and graceful exit |
| Input validation | Checks if order exists in `menu_prices` |
| Arithmetic | Subtotal, tax, service fee, grand total |

---

## Known Limitations / Future Improvements

- [ ] Input is case-sensitive — `"coffee latte"` won't match `"Coffee Latte"`
- [ ] No protection against non-numeric input for quantity (will crash on letters)
- [ ] Tax rate label on receipt says 2% but the actual rate applied is 20%
- [ ] Evil-status check only covers 3 hardcoded names
- [ ] Could be extended with a GUI, database, or web interface

---

## Author

Built as a Python learning exercise covering conditionals, loops, dictionaries, and user input handling.
