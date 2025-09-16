# Function to remove extra spaces (leading and trailing spaces) from a string
def remove_extra_spaces(s):
    # Removing leading spaces by checking the first character
    while len(s) > 0 and s[0] == ' ':
        s = s[1:]
    # Removing trailing spaces by checking the last character
    while len(s) > 0 and s[-1] == ' ':
        s = s[:-1]
    return s

# Function to manually separate a string by a specified delimiter (in this case, comma)
def custom_separate(s, delimiter):
    result = []
    current = ""
    for char in s:
        if char == delimiter:
            result.append(current)
            current = ""
        else:
            current += char
    if current:  # Add the last part if any
        result.append(current)
    return result

# Function to read products from a file and return them as a dictionary
def read_products():
    products = {} 
    try:
        # Open the "products.txt" file for reading
        with open("products.txt", "r") as f:
            lines = f.readlines()  
            current_id = 1  # Initialize the product ID starting from 1
            for line in lines:
                # Remove any leading and trailing spaces from the line using remove_extra_spaces
                cleaned_line = remove_extra_spaces(line)
                # Separate the line into parts using the custom_separate function 
                parts = custom_separate(cleaned_line, ",")  
                # Check if the line has exactly 5 elements (name, brand, qty, cost, country)
                if len(parts) == 5:
                    name, brand, qty, cost, country = parts  # Unpack the parts into variables
                    try:
                        # Add the product to the products dictionary and create a dictionary with details of the product
                        products[str(current_id)] = {
                            "name": remove_extra_spaces(name),  
                            "brand": remove_extra_spaces(brand),  
                            "quantity": int(remove_extra_spaces(qty)),  
                            "cost_price": float(remove_extra_spaces(cost)), 
                            "selling_price": float(remove_extra_spaces(cost)) * 2,  # Calculate selling price as double the cost
                            "country": remove_extra_spaces(country)  
                        }
                        current_id += 1  # Increment the current ID for the next product
                    except ValueError:
                        # Handle invalid data conversion 
                        error_message = "Skipping invalid entry: " + remove_extra_spaces(line)
                        print(error_message)
    except FileNotFoundError:
        # If the "products.txt" file is not found, print an error message
        error_message = "products.txt not found. Starting with empty inventory."
        print(error_message)
    return products  # Return the dictionary of products
