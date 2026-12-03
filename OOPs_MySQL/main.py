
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

    # Add item
    def add_item(self, item_type):

        name = input("Enter item name: ")
        location = input("Enter location: ")
        person = input("Enter your name: ")
        contact = input("Enter contact: ")

        query = "INSERT INTO items(type, name, location, person, contact) VALUES(%s,%s,%s,%s,%s)"

        values = (item_type, name, location, person, contact)

        mycursor.execute(query, values)
        mydb.commit()

        print("Item added successfully!")


    # View all items
    def view_items(self):

        mycursor.execute("SELECT * FROM items")

        result = mycursor.fetchall()

        for i in result:
            print(i)


    # Search item
    def search_item(self):

        name = input("Enter item name: ")

        query = "SELECT * FROM items WHERE name = %s"

        mycursor.execute(query, (name,))

        result = mycursor.fetchall()

        for i in result:
            print(i)

        if len(result) == 0:
            print("Item not found!")


    # Update item status
    def mark_returned(self):

        item_id = input("Enter item ID: ")

        query = "UPDATE items SET status = 'Returned' WHERE id = %s"

        mycursor.execute(query, (item_id,))
        mydb.commit()

        if mycursor.rowcount > 0:
            print("Item returned successfully!")
        else:
            print("Invalid item ID!")


    # Main menu
    def main_menu(self):

        while True:

            print("\n--- CAMPUS LOST & FOUND ---")
            print("1. Report Lost Item")
            print("2. Report Found Item")
            print("3. View All Items")
            print("4. Search Item")
            print("5. Mark as Returned")
            print("6. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_item("Lost")

            elif choice == "2":
                self.add_item("Found")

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

# Call menu
obj.main_menu()

# Close connection
mycursor.close()
mydb.close()
