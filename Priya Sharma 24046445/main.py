"""
This is the main Python file from which we run operations for the WeCare System.
We give users the option to view products, buy products, restock products, or exit.
"""

# Importing functions from other modules for reading products, updating products, and performing core operations
from read import read_products
from write import update_products
from operation import view_all_products, buy_products, restock_products

# Function to display the main menu options to the user
def display_main_menu():
    print("\n----- WeCare System -----")
    print("1: View All Products")
    print("2: Buy Products")
    print("3: Restock Products")
    print("4: Exit")

# Main function that controls the flow of the program
def main():
    # Read products from the text file and store in a dictionary
    products = read_products()
    print("Welcome to the WeCare System")

    # Infinite loop to keep the menu running until the user exits
    while True:
        display_main_menu()
        choice = input("Enter your choice: ")  # Take user input
        print("\n")
        
        # Handle viewing all products
        if choice == "1":
            print("*--------------------------------------------------*")
            print("\n")
            view_all_products(products)
            print("*--------------------------------------------------*")
        
        # Handle buying products
        elif choice == "2":
            print("\n")
            print("*--------------------------------------------------*")
            buy_products(products)  # Perform buying logic
            update_products(products)# Update products.txt after purchase
            print("*--------------------------------------------------*")
        
        # Handle restocking products
        elif choice == "3":
            print("\n")
            print("*--------------------------------------------------*")
            restock_products(products)# Perform restocking logic
            update_products(products)# Update products.txt after restocking
            print("*--------------------------------------------------*")
        
        # Exit the program
        elif choice == "4":
            print("\n")
            print("*--------------------------------------------------*")
            print("Thank you for Choosing the WeCare System!")
            print("*--------------------------------------------------*")
            break  # Exit the loop and program
        
        # Handle invalid input
        else:
            print("Sorry!!! There is an error while entering the number. Look at the options carefully and Enter numbers")

# Entry point of the program
if __name__ == "__main__":
    main()
