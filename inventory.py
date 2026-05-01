
#import python built in modules#

import os
from tabulate import tabulate
from pprint import pprint
import csv
from rich.console import Console
os.system("cls")


#========The beginning of the class==========
class Shoe:
    #define init and assign properties
    def __init__(self, country, code, product, cost, quantity):
        """ Initialize the following attributes country, code, product, cost and quantity"""
        self.country = country
        self.code = code
        self.product = product
        self.cost = int(cost)
        self.quantity = int(quantity)


    # def cost and return cost if necessary
    def get_cost(self):
        return self.cost


    # def quantity and return quantity if necesary
    def get_quantity(self):
        return self.quanity


    # return objects as string to print list
    def __str__(self):
        return f"{self.country}, {self.code}, {self.product}, {self.cost}, {self.quantity}"


# declare shoe_list array to store inventory data.
shoe_list = []


#==========Functions outside the class==============
# read data from inventory.txt with csv reacer.
def read_shoes_data(filepath, delimiter):
    try:
        # Use 'with open' to ensure the file is closed automatically
        with open(filepath, 'r+') as file:
#           lines = csv.reader(file)
            #Skip header record
            next(file)
            #Iterate through input file
            for row in file:
                #remove leading/trailing whitespace and split by comma
                line = row.strip().split(delimiter)
                #declare oject variable inside shoe class
                object = Shoe(line[0], line[1], line[2], line[3], line[4])
                #append object variable to shoe list making it part of a class
                shoe_list.append(object)
    # Error if file not found
    except FileNotFoundError:
        print(f"Error: The file '{filepath}' was not found.")


# Set up function to determine the value for an item
def value_per_item():
    #Clear terminal screen
    os.system("cls")
    #Iterate through shoe list
    for item in shoe_list:
        #Get product attribute from shoe list and assign variable
        item_name = item.product
        #Calculate value with cost and quantity attributes
        item_value = item.cost * item.quantity
        #Print value
        print(f"Item Product: {item_name} - Item Value = ${item_value:,.2f}")


# Set up function to serach for shoe information shoe upon user input
def search_for_shoe():
    os.system("cls")
    print("")
    num_columns = 4
    #Iterate through shoe list and Enumerate through list so user can choose with a numbered option
    for i, item in enumerate(shoe_list):
        #Assign varible with code attribute
        shoe_code = item.code
        # Adjust 15 to fit your longest string
        print(shoe_code.ljust(15), end="")
        # New line after every 'num_cols' items
        if (i + 1) % num_columns == 0:
            print("")
    #Try and except loop to make sure user enters correct number.
    error_counter = 0
    while True:
        try:
            # 3. Take user input and convert to integer
            choice = input("\nEnter the SKU number from the list: ")
            for code_item in shoe_list:
                check_code = code_item.code
                if check_code == choice:
                    error_counter = 1
            if error_counter == 1:
                break
            else:
                raise ValueError
        except ValueError:
            print("Your SKU input is not in the list.")


    #Iterate through shoe list based on user code attribute
    for item in shoe_list:
        #Use conditional to print all attributes for selected shoe.
        if choice == item.code:
            print(f"You chose: {choice}")
            print(f"Country: {item.country}, Product: {item.product}, "
                  f"Cost: ${item.cost:,.2f}, Quantity: {item.quantity}")


# Set up function to print the highest quantity in a shoe list.
def highest_quantity():
    os.system("cls")
    print("")
    #assign max quantity with max function iterating through shoe list and checking quantity attribute
    max_qty = max(item.quantity for item in shoe_list)
    #iterate through shoe list
    for product in shoe_list:
        #assign quantity with quantity attribue.
        quantity = product.quantity
        #Conditional on quantity and print for sale.
        if quantity == max_qty:
            print(f"{product.product} is for sale!")


# Set up function to ask the user to input shoe information and add the object to the current shoe list
def capture_shoe():
    os.system("cls")
    print("")
    #Pick the 1st item and show as an example of how the user should input a new shoe item.
    print(f"Here is and example of information to enter a shoe item.")
    print("")
    print(f"Country: {shoe_list[0].country}, Code: {shoe_list[0].code} Product: {shoe_list[0].product}, "
          f"Cost: {shoe_list[0].cost}, Quantity: {shoe_list[0].quantity}")
    print("")
    print("Please enter new shoe information.")
    print("")
    #Start requesting user to input new shoe item
    new_country = input("Please enter origin country for the new shoe: ")
    new_code = input("Please enter a new product code for the new shoe: ")
    new_product = input("Please enter a name for the new shoe: ")
    # Set up try and except loops to ensure user enters integers for cost and quantity
    while True:
        try:
            new_cost = int(input("Please enter the cost for the new shoe: "))
            break
        except ValueError:
            print("Invalid input! Please enter a whole number.")
    while True:
        try:
            new_qty = int(input("Please_enter quantity of the new shoe: " ))
            break
        except ValueError:
            print("Invalid input! Please enter a whole number.")
    #Add ojbect to shoe class
    add_object = Shoe(new_country, new_code, new_product, new_cost, new_qty)
    #Append added object to shoe list
    shoe_list.append(add_object)
    #Itereate through shoe list again and print new list with added item.
    for items in shoe_list:
        print(f"Updated List: {items}")


# Set up function to print the shoe product with the lowest quantity
def lowest_quantity():
    os.system("cls")
    print("")
    #assign minimum value from quantity attribute using min function
    min_qty = min(item.quantity for item in shoe_list)
    temp_data = []
    #Iterate through shoe list and math min_aty with quantity attribute in shoe list.
    for items in shoe_list:
        #Assign code attribute to variable in iteration to ensure match when updating inventory.txt file
        shoe_low_code = items.code
        if min_qty == items.quantity:
            print(f"{items.product} has the lowest quantity.  ({items.quantity})")
            print("")
            #Ask user it they want to add to the quantity and ensure user enters y or n
            while True:
                choice = input(f"Do you want to add more quantity to {items.product}? (y/n): ").strip().lower()
                if choice in ['y', 'yes']:
                    print("")
                    print(f"Product Name: {items.product}, Previous Quantity: {items.quantity}")
                    #Use try and except loop to ensure user enters an integer
                    while True:
                        try:
                            # Ask user how many shoes to add to inventory and assign integer variable.
                            add_quantity = int(input("Please enter how many shoes to add to inventory: "))
                            #Calculate total quantity and update Shoe attribute.
                            items.quantity += add_quantity
                            #new_quantity = items.quantity
                            print("")
                            print(f"Product Name: {items.product}, New Quantity: {items.quantity}, inventory table has been updated.")
                            with open("inventory.txt", 'w+', newline='', encoding = "UTF-8") as f:
                                headers = ['Country','Code','Product','Cost','Quantity']
                                writer = csv.writer(f, delimiter=',')
                                writer.writerow(headers)
                                for items in shoe_list:
                                    writer.writerow([items.country, items.code, items.product, items.cost, items.quantity])
                            break
                        except ValueError:
                            print("Invalid input! Please enter a whole number.")
                    break
                elif choice in ['n', 'no']:
                    print("No quantity will be added..")
                    print("")
                    break
                else:
                    print("Invalid choice. Please enter 'y' or 'n'.")


# Set up function to view all the shoes in the list
def view_all():
    #assign table data with shoe list attributes
    table_data = [str(p).split(", ") for p in shoe_list]
    #Create header record
    headers = ["Country", "SKU Code", "Product Name", "($) Cost", "Quantity"]
    #Format and print the table and use tabulate to print table in grid format
    print(tabulate(table_data, headers=headers, tablefmt="grid"))


# Set up function to run a menu that asks for user to make a request.
def run_menu():
    os.system("cls")
    console = Console()
    exit_loops = False
    #Set up hardcoded user option to pick which functions to run
    while True:
        console.print(f"[u]Inventory system options[/u]")
        print("")
        print(f"1: Capture shoe data and add shoe product to list.")
        print(f"2: View shoe list information.")
        print(f"3: Restock shoe items with low inventory.")
        print(f"4: Search for shoe using SKU code.")
        print(f"5: Calculate and print the total value per item.")
        print(f"6: Show me the shoe product with the highest quantity.")
        print(f"7: Quit")
        print("")
        choice = input("Please choose (1-7): ")
        #Set up conditional if statements to run functions based on user choice.
        if choice == '1':
            capture_shoe()
            print("")
        elif choice == '2':
            view_all()
            print("")
        elif choice == '3':
            lowest_quantity()
            # Set up loop to check if user wants to choose another option or not
        elif choice == '4':
            search_for_shoe()
            print("")
        elif choice == '5':
            value_per_item()
            print("")
        elif choice == '6':
            highest_quantity()
            print("")
            # Set up loop to check if user wants to choose another option or not
        elif choice == '7':
            os.system("cls")
            print("")
            print(f"Thank you, your session is finished.")
            break
        else:
            os.system("cls")
            print("Invalid Option, please try again.")
            print("")
        # Set up loop to check if user wants to choose another option or not
        while True:
            repeat = input("Do you want to choose another option? (y/n): ").strip().lower()
            if repeat == 'y':
                os.system("cls")
                break
            elif repeat == 'n':
                exit_loops = True
                os.system("cls")
                print("")
                print(f"Thank you, your session is finished.")
                break
            else:
                print("Invalid input. Please enter 'y' or 'n'.")
                break
        if exit_loops:
            break


#call function to read inventory.txt data and pass filename with delimiter
read_shoes_data('inventory.txt', ',')
#call function to read inventory.txt data and pass filename with delimiter
run_menu()