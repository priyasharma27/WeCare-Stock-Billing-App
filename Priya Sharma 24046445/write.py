# Imports the datetime module for working with dates and times 
import datetime

def remove_extra_spaces(s):
    while len(s) > 0 and s[0] == ' ':
        s = s[1:]
    while len(s) > 0 and s[-1] == ' ':
        s = s[:-1]
    return s

# Function to update products in a file
def update_products(products):
    with open("products.txt", "w") as f:
        for product in products.values():
            line = product['name'] + "," + product['brand'] + "," + str(product['quantity']) + "," + str(int(product['cost_price'])) + "," + product['country'] + "\n"
            f.write(line)
    print("*" + "_" * 50 + "*")
    print("Inventory has been updated.")
    print("*" + "_" * 50 + "*")

# Function to restock a product or add a new product, including 13% VAT on cost
def restock_product(products, product_name, quantity_added, new_cost_price, brand, country):
    if product_name in products:
        products[product_name]['quantity'] += quantity_added
        vat_cost = new_cost_price * 1.13 # Apply 13% VAT
        products[product_name]['cost_price'] = vat_cost # Update the cost price
        print("Product '" + product_name + "' restocked with " + str(quantity_added) + " units. New cost price (with 13% VAT): Rs. " + str(round(vat_cost, 2)))
    else:
        vat_cost = new_cost_price * 1.13  # Apply 13% VAT for new product
         # Add new product to the products dictionary
        products[product_name] = {
            "name": product_name,
            "brand": brand,
            "quantity": quantity_added,
            "cost_price": vat_cost,
            "country": country
        }
        print("New product '" + product_name + "' added with " + str(quantity_added) + " units. Cost price (with 13% VAT): Rs. " + str(round(vat_cost, 2)))

# Function to generate and print an invoice and save it to a file
def write_invoice(name, items, total, vat_percent, is_customer, is_member=False):
    now = datetime.datetime.now() # Get current date and time
    timestamp = now.strftime("%Y%m%d_%H%M%S")  # Format timestamp for file name

    name_clean = name.replace(" ", "_")  # Replace spaces with underscores in name
    filename = name_clean + "_" + timestamp + ".txt"   # Generate file name

    delivery_charge = 150 if is_customer else 0 # Set delivery charge for customers, 0 for vendors

    # Calculate total discounts at the product level (individual item discounts)
    product_discount_total = 0
    for item in items:
        if item.get("discounted", False) and "original_price" in item:
            discount_amount = item["quantity"] * (item["original_price"] - item["price"])
            product_discount_total += discount_amount

    total_after_product_discount = total - product_discount_total

    # Apply membership discount (10% if the customer is a member)
    member_discount = total_after_product_discount * 0.10 if is_customer and is_member else 0

    subtotal = total_after_product_discount - member_discount
    vat = (vat_percent / 100) * subtotal # Calculate VAT
    net_total = subtotal + vat + delivery_charge # Calculate final net total

    label = "Customer" if is_customer else "Vendor"

    # Console output of the invoice
    print("*" + "_" * 100 + "*")
    print(" " * 35 + "INVOICE / BILL")
    print("*" + "_" * 100 + "*\n")

    print("Type" + " " * (25 - len("Type")) + ": " + label)
    print("Name" + " " * (25 - len("Name")) + ": " + name)
    print("Date" + " " * (25 - len("Date")) + ": " + now.strftime("%Y-%m-%d %H:%M:%S") + "\n")

    print("Product" + " " * (20 - len("Product")) + "Brand" + " " * (15 - len("Brand")) + "Qty  Free  Price     Line Total   Discount")
    print("-" * 100)
    
    # Loop through items to display their details
    for item in items:
        line_total = item["price"] * item["quantity"]
        discount_note = "-" 
        if item.get("discounted", False) and "original_price" in item:
            discount_amount = item["quantity"] * (item["original_price"] - item["price"])
            discount_note = "Rs. " + str(round(discount_amount, 2))

        row = item['name'] + " " * (20 - len(item['name'])) + item['brand'] + " " * (15 - len(item['brand']))
        row += str(item['quantity']) + " " * (5 - len(str(item['quantity']))) + str(item.get('free', 0)) + " " * (6 - len(str(item.get('free', 0)))) 
        row += str(round(item['price'], 2)) + " " * (10 - len(str(round(item['price'], 2)))) + str(round(line_total, 2)) + " " * (13 - len(str(round(line_total, 2)))) 
        row += discount_note + " " * (10 - len(discount_note))
        print(row)
    # Print summary of discounts and total amounts
    print("-" * 100)
    print("Product Discounts" + " " * (30 - len("Product Discounts")) + ": -Rs. " + str(round(product_discount_total, 2)))
    if is_member:
        print("Membership Discount (10%)" + " " * (30 - len("Membership Discount (10%)")) + ": -Rs. " + str(round(member_discount, 2)))
    print("Subtotal" + " " * (30 - len("Subtotal")) + ": Rs. " + str(round(subtotal, 2)))
    print(("VAT (" + str(vat_percent) + "%)" + " " * (30 - len("VAT (" + str(vat_percent) + "%)"))) + ": Rs. " + str(round(vat, 2)))
    print("Delivery Charge" + " " * (30 - len("Delivery Charge")) + ": Rs. " + str(delivery_charge))
    print("Net Total" + " " * (30 - len("Net Total")) + ": Rs. " + str(round(net_total, 2)))
    print("*" + "_" * 100 + "*")
    print("Thank you for using the WeCare System!")
    print("*" + "_" * 100 + "*")

    # File output of the invoice (saved to text file)
    with open(filename, "w") as f:
        f.write("*" + "_" * 100 + "*\n")
        f.write(" " * 35 + "INVOICE / BILL\n")
        f.write("*" + "_" * 100 + "*\n\n")

        f.write("Type" + " " * (25 - len("Type")) + ": " + label + "\n")
        f.write("FullName" + " " * (25 - len("FullName")) + ": " + name + "\n")
        f.write("Date" + " " * (25 - len("Date")) + ": " + now.strftime("%Y-%m-%d %H:%M:%S") + "\n\n")

        f.write("Product" + " " * (20 - len("Product")) + "Brand" + " " * (15 - len("Brand")) + "Qty  Free  Price     Line Total   Discount\n")
        f.write("-" * 100 + "\n")

        for item in items:
            line_total = item["price"] * item["quantity"]
            discount_note = "-"
            if item.get("discounted", False) and "original_price" in item:
                discount_amount = item["quantity"] * (item["original_price"] - item["price"])
                discount_note = "Rs. " + str(round(discount_amount, 2))

            row = item['name'] + " " * (20 - len(item['name'])) + item['brand'] + " " * (15 - len(item['brand']))
            row += str(item['quantity']) + " " * (5 - len(str(item['quantity']))) + str(item.get('free', 0)) + " " * (6 - len(str(item.get('free', 0)))) 
            row += str(round(item['price'], 2)) + " " * (10 - len(str(round(item['price'], 2)))) + str(round(line_total, 2)) + " " * (13 - len(str(round(line_total, 2)))) 
            row += discount_note + " " * (10 - len(discount_note))
            f.write(row + "\n")

        f.write("-" * 100 + "\n")
        f.write("Product Discounts" + " " * (30 - len("Product Discounts")) + ": -Rs. " + str(round(product_discount_total, 2)) + "\n")
        if is_member:
            f.write("Membership Discount (10%)" + " " * (30 - len("Membership Discount (10%)")) + ": -Rs. " + str(round(member_discount, 2)) + "\n")
        f.write("Subtotal" + " " * (30 - len("Subtotal")) + ": Rs. " + str(round(subtotal, 2)) + "\n")
        f.write(("VAT (" + str(vat_percent) + "%)" + " " * (30 - len("VAT (" + str(vat_percent) + "%)"))) + ": Rs. " + str(round(vat, 2)))
        f.write("Delivery Charge" + " " * (30 - len("Delivery Charge")) + ": Rs. " + str(delivery_charge) + "\n")
        f.write("Net Total" + " " * (30 - len("Net Total")) + ": Rs. " + str(round(net_total, 2)) + "\n")
        f.write("*" + "_" * 100 + "*\n")
        f.write("Thank you for using the WeCare System!\n")
        f.write("*" + "_" * 100 + "*\n")

    print("\nInvoice saved as " + filename) # Print message when the invoice file is saved
