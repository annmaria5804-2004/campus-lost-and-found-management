
import mysql.connector

# Database connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="campus_db"
)

mycursor = mydb.cursor()

print("Connected successfully!")


class LostFoundTracker:

    # Add item This function is used to add a new lost or found item.
    def add_item(self, item_type): # Receives whether the item is Lost or Found.eg: self.add_item("Lost") or self.add_item("Found")

        name = input("Enter item name: ")
        location = input("Enter location: ")
        person = input("Enter your name: ")
        contact = input("Enter contact: ")

        query = "INSERT INTO items(type, name, location, person, contact) VALUES(%s,%s,%s,%s,%s)"
# items – Table name. %s – Placeholder for values supplied by Python. Why use %s? It allows us to pass user input safely into the SQL query instead of directly joining input into the query.
        values = (item_type, name, location, person, contact)

        mycursor.execute(query, values) # Executes the SQL INSERT query using the values.
        mydb.commit() # What is commit? commit() permanently saves the changes to the database.

        print("Item added successfully!")


    # View all items. This function displays all the items stored in the database.
    def view_items(self):

        mycursor.execute("SELECT * FROM items") # direct query to this.

        result = mycursor.fetchall() # It retrieves all the records returned by the SELECT query.

        for i in result:
            print(i)


    # Search item, This function searches for an item using its name.
    def search_item(self):

        name = input("Enter item name: ")

        query = "SELECT * FROM items WHERE name = %s" # name = %s – Find records where the item name matches the given input.

        mycursor.execute(query, (name,)) # is a tuple containing one value.

        result = mycursor.fetchall()

        for i in result:
            print(i)

        if len(result) == 0: # len() returns the number of elements.
            print("Item not found!")


    # Update item status. This function updates the status of an item when it is returned to its owner.
    def mark_returned(self):

        item_id = input("Enter item ID: ")

        query = "UPDATE items SET status = 'Returned' WHERE id = %s"
# - UPDATE – Used to modify existing records.
# - items – Table name.
# - SET – Specifies what we want to change.
# - status = 'Returned' – Changes the status to Returned.
# - WHERE id = %s – Updates only the record with the given ID.
        mycursor.execute(query, (item_id,))
        mydb.commit() # commit() – Saves the changes permanently.

        if mycursor.rowcount > 0: # 
            print("Item returned successfully!")
        else:
            print("Invalid item ID!")

# rowcount tells us how many rows were affected by the last SQL query.
# - > 0 – At least one row was updated.
# - 0 – No rows were updated.
# Therefore, it displays the appropriate message.

#     # Main menu . This function displays the main menu and allows the user to select an operation.
    def main_menu(self):

        while True: # Here, True means the menu continues running until we explicitly stop it.

            print("\n--- CAMPUS LOST & FOUND ---")
            print("1. Report Lost Item")
            print("2. Report Found Item")
            print("3. View All Items")
            print("4. Search Item")
            print("5. Mark as Returned")
            print("6. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_item("Lost") # If the user enters 1, the add_item() function is called with "Lost"

            elif choice == "2":
                self.add_item("Found") # If the user enters 2, the add_item() function is called with "Found".

            elif choice == "3":
                self.view_items()

            elif choice == "4":
                self.search_item()

            elif choice == "5":
                self.mark_returned()

            elif choice == "6":
                print("Thank you!")
                break

            else:
                print("Invalid choice!")


# Create object
obj = LostFoundTracker()

# Call menu and Now the menu starts displaying, and the user can select different operations.
obj.main_menu() 

# Close connection
mycursor.close()
mydb.close()

# mycursor.close() – Closes the cursor.
# mydb.close() – Closes the database connection.

##########main##########################
# cd /d/lost-and-found-tracker
# code .
#or---------------------
# cd /d/lost-and-found-tracker
# code OOPs_MySQL/main.py
