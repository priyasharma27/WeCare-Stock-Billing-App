# Imports the datetime module for working with dates and times 
import datetime
from write import write_invoice  # Importing a custom function to write the invoice
def custom_trim(s):
    whitespace = [' ', '\t', '\n', '\r', '\v', '\f']
    start = 0
    end = len(s) - 1

    while start <= end and s[start] in whitespace:
        start += 1
    while end >= start and s[end] in whitespace:
        end -= 1

    return s[start:end+1]
# Pads text on the right with spaces to reach a desired width
def pad_right(text, width):
    text = str(text)
    if len(text) >= width:
        return text
    return text + ' ' * (width - len(text))

# Safe input function that ensures user input can be converted to a specific type
def safe_input(prompt, expected_type):
    while True:
        try:
            value = input(prompt)
            value = custom_trim(value)
            return expected_type(value)
        except ValueError:
            print("Invalid input. Please enter a " + expected_type.__name__ + ".")

# Validates full name: requires at least two words, not all numeric, and all alphabetic
def validate_full_name(name):
    parts = name.split()
    if len(parts) < 2:
        return False
    if all(part.isdigit() for part in parts):
        return False
    if not all(part.replace("-", "").isalpha() for part in parts):
        return False
    return True

# Validates a phone number to ensure it is 10 digits long
def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10

# Normalizes product names: removes spaces and converts to lowercase for comparison
def normalize_name(name):
    return name.replace(" ", "").lower()

# Displays all products in a formatted table
def view_all_products(products):
    print()
    print("Available Products:")
    print("ID    Name                     Brand          Sell Price  Qty     Country")
    print("----------------------------------------------------------------------")
    for pid, p in products.items():
        print(
            pad_right(pid, 6) +
            pad_right(p['name'], 25) +
            pad_right(p['brand'], 15) +
            pad_right(round(p['selling_price'], 2), 12) +
            pad_right(p['quantity'], 8) +
            p['country']
        )
    print()

# Allows customers to buy products; includes promotional offers and discount handling
def buy_products(products):
    purchased = []
    total = 0

    while True:
        view_all_products(products)
        name_input = custom_trim(input("Enter product name to buy: "))
        name = normalize_name(name_input)
        selected = None

        for pid, p in products.items():
            if normalize_name(p['name']) == name:
                selected = (pid, p)
                break
        if not selected:
            print("Product not found.")
            continue

        try:
            qty = int(input("Enter quantity to buy: "))
            if qty <= 0:
                print("Quantity must be positive.")
                continue
        except:
            print("Invalid quantity.")
            continue

        pid, prod = selected
        free = qty // 3 # Every 3 items bought gives 1 free
        needed = qty + free

        if needed <= prod['quantity']:
            prod['quantity'] -= needed
            print("Congratulations! You received " + str(free) + " free item(s) as part of our offer!")
            total += prod["selling_price"] * qty
            purchased.append({
                "name": prod["name"],
                "brand": prod["brand"],
                "quantity": qty,
                "free": free,
                "price": prod["selling_price"],
                "original_price": prod["selling_price"],
                "discounted": False
            })
        elif qty <= prod['quantity']:
            print("Only enough stock for the paid items (no free item).")
            print("As a goodwill gesture, you're receiving a 10% discount on this product.")
            discount_price = prod["selling_price"] * 0.9
            prod['quantity'] -= qty
            total += discount_price * qty
            purchased.append({
                "name": prod["name"],
                "brand": prod["brand"],
                "quantity": qty,
                "free": 0,
                "price": discount_price,
                "original_price": prod["selling_price"],
                "discounted": True
            })
        else:
            print("Not enough stock. Try again.")
            continue

        again = custom_trim(input("Buy another product? (y/n): ").lower())
        if again != "y":
            break

    print("*--------------------------------------------------*")

    if purchased:
        while True:
            cname = custom_trim(input("Enter customer full name: "))
            if not validate_full_name(cname):
                print("Please enter a valid full name (first and last, not digits only).")
            else:
                break

        while True:
            cphone = custom_trim(input("Enter phone number: "))
            if not validate_phone(cphone):
                print("Phone number must be 10 digits.")
            else:
                break

        caddr = custom_trim(input("Enter address: "))
        write_invoice(cname, purchased, total, 13, True)
        print("*--------------------------------------------------*")

# Allows restocking of products by a vendor/supplier
def restock_products(products):
    restocked = []
    total = 0
    vendor = custom_trim(input("Enter vendor/supplier name: "))

    print()
    print("Available Products:")
    print("ID    Name                     Brand          Cost Price  Qty     Country")
    print("----------------------------------------------------------------------")
    for pid, p in products.items():
        print(
            pad_right(pid, 6) +
            pad_right(p['name'], 25) +
            pad_right(p['brand'], 15) +
            pad_right(round(p['cost_price'], 2), 12) +
            pad_right(p['quantity'], 8) +
            p['country']
        )
    print()

    while True:
        pname_input = custom_trim(input("Enter product name to restock: "))
        pname = normalize_name(pname_input)
        pid = None
        for key, val in products.items():
            if normalize_name(val['name']) == pname:
                pid = key
                break

        qty = safe_input("Enter quantity: ", int)
        if qty <= 0:
            print("Quantity must be positive.")
            continue

        if pid:
            change = custom_trim(input("Has the cost price changed? (y/n): ").lower())
            if change == "y":
                new_cost = safe_input("Enter new cost price: ", float)
                if new_cost <= 0:
                    print("Cost must be positive.")
                    continue
                products[pid]['cost_price'] = new_cost
                products[pid]['selling_price'] = new_cost * 2
            products[pid]['quantity'] += qty
            cost = products[pid]['cost_price']
            brand = products[pid]['brand']
            name_for_log = products[pid]['name']
        else:
            name_for_log = pname_input
            brand = custom_trim(input("Enter brand: "))
            cost = safe_input("Enter cost price: ", float)
            if cost <= 0:
                print("Cost must be positive.")
                continue
            country = custom_trim(input("Enter country: "))
            pid = "P" + str(len(products)+1).zfill(3)
            products[pid] = {
                "name": pname_input,
                "brand": brand,
                "quantity": qty,
                "cost_price": cost,
                "selling_price": cost * 2,
                "country": country
            }

        restocked.append({
            "name": name_for_log,
            "brand": brand,
            "quantity": qty,
            "free": 0,
            "price": cost
        })
        total += cost * qty

        again = custom_trim(input("Restock more? (y/n): ").lower())
        if again != "y":
            break

    print()
    print("Restocked Items:")
    print("Product                  Brand          Qty   Cost Price")
    print("------------------------------------------------------------")
    for item in restocked:
        print(
            pad_right(item['name'], 25) +
            pad_right(item['brand'], 15) +
            pad_right(item['quantity'], 6) +
            str(round(item['price'], 2))
        )

    write_invoice(vendor, restocked, total, 13, True)
    
# Updates the inventory by writing all products to "products.txt"
def update_products(products):
    with open("products.txt", "w") as f:
        for product in products.values():
            f.write(product['name'] + "," +
                    product['brand'] + "," +
                    str(product['quantity']) + "," +
                    str(int(product['cost_price'])) + "," +
                    product['country'] + "\n")
    print("*", "_" * 50, "*")
    print("Inventory has been updated.")
    print("*", "_" * 50, "*")
