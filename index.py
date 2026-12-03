# Campus Lost and Found Management System

lost_items = []
found_items = []


# FUNCTION 1: REPORT LOST ITEM
def report_lost_item():
    print("\n========== REPORT LOST ITEM ==========")
    item = {}
    item["name"] = input("Enter item name: ")
    item["category"] = input("Enter category: ")
    item["location"] = input("Enter location: ")
    item["date"] = input("Enter date: ")
    item["description"] = input("Enter description: ")
    item["status"] = "Lost"

    lost_items.append(item)

    print("\nLost item reported successfully.")


# FUNCTION 2: REPORT FOUND ITEM
def report_found_item():

    print("\n========== REPORT FOUND ITEM ==========")

    item = {}

    item["name"] = input("Enter item name: ")
    item["category"] = input("Enter category: ")
    item["location"] = input("Enter location: ")
    item["date"] = input("Enter date: ")
    item["description"] = input("Enter description: ")
    item["status"] = "Found"

    found_items.append(item)

    print("\nFound item reported successfully.")


# FUNCTION 3: VIEW LOST ITEMS
def view_lost_items():

    print("\n========== LOST ITEMS ==========")

    if len(lost_items) == 0:
        print("No lost items have been reported.")
    else:

        for i in range(len(lost_items)):

            print("\nLost Item", i + 1)
            print("Item Name:", lost_items[i]["name"])
            print("Category:", lost_items[i]["category"])
            print("Location:", lost_items[i]["location"])
            print("Date:", lost_items[i]["date"])
            print("Description:", lost_items[i]["description"])
            print("Status:", lost_items[i]["status"])


# FUNCTION 4: VIEW FOUND ITEMS
def view_found_items():

    print("\n========== FOUND ITEMS ==========")

    if len(found_items) == 0:
        print("No found items have been reported.")
    else:

        for i in range(len(found_items)):

            print("\nFound Item", i + 1)
            print("Item Name:", found_items[i]["name"])
            print("Category:", found_items[i]["category"])
            print("Location:", found_items[i]["location"])
            print("Date:", found_items[i]["date"])
            print("Description:", found_items[i]["description"])
            print("Status:", found_items[i]["status"])


# FUNCTION 5: SEARCH ITEM
def search_item():

    print("\n========== SEARCH ITEM ==========")

    search_name = input("Enter item name to search: ")

    found = False

    # Search in lost items
    for item in lost_items:

        if item["name"].lower() == search_name.lower():

            print("\nLost Item Found")
            print("Item Name:", item["name"])
            print("Category:", item["category"])
            print("Location:", item["location"])
            print("Date:", item["date"])
            print("Description:", item["description"])
            print("Status:", item["status"])

            found = True

    # Search in found items
    for item in found_items:

        if item["name"].lower() == search_name.lower():

            print("\nFound Item Found")
            print("Item Name:", item["name"])
            print("Category:", item["category"])
            print("Location:", item["location"])
            print("Date:", item["date"])
            print("Description:", item["description"])
            print("Status:", item["status"])

            found = True

    if found == False:
        print("\nNo item found with this name.")


# FUNCTION 6: FIND POSSIBLE MATCH
def find_match():

    print("\n========== FIND POSSIBLE MATCH ==========")

    if len(lost_items) == 0 or len(found_items) == 0:

        print("Both lost and found item records are required.")

    else:

        match_found = False

        for lost in lost_items:

            for found in found_items:

                if (lost["name"].lower() == found["name"].lower()
                        and lost["category"].lower() == found["category"].lower()
                        and lost["location"].lower() == found["location"].lower()):

                    print("\n***** POSSIBLE MATCH FOUND *****")

                    print("\nLost Item:")
                    print("Name:", lost["name"])
                    print("Category:", lost["category"])
                    print("Location:", lost["location"])

                    print("\nFound Item:")
                    print("Name:", found["name"])
                    print("Category:", found["category"])
                    print("Location:", found["location"])

                    print("\nPlease verify the item before claiming it.")

                    match_found = True

        if match_found == False:
            print("No possible match found.")

# FUNCTION 7: UPDATE STATUS
def update_status():

    print("\n========== UPDATE ITEM STATUS ==========")

    print("1. Update Lost Item")
    print("2. Update Found Item")

    choice = input("Enter your choice: ")

    if choice == "1":

        if len(lost_items) == 0:
            print("No lost items available.")

        else:

            for i in range(len(lost_items)):
                print(i + 1, ".", lost_items[i]["name"])

            number = int(input("Enter item number: "))

            if number >= 1 and number <= len(lost_items):

                print("\n1. Lost")
                print("2. Found")
                print("3. Returned")

                status_choice = input("Enter new status: ")

                if status_choice == "1":

                    lost_items[number - 1]["status"] = "Lost"
                    print("Status updated successfully.")

                elif status_choice == "2":

                    lost_items[number - 1]["status"] = "Found"
                    print("Status updated successfully.")

                elif status_choice == "3":

                    lost_items[number - 1]["status"] = "Returned"
                    print("Status updated successfully.")

                else:

                    print("Invalid status choice.")

            else:
                print("Invalid item number.")

    elif choice == "2":

        if len(found_items) == 0:
            print("No found items available.")

        else:

            for i in range(len(found_items)):
                print(i + 1, ".", found_items[i]["name"])

            number = int(input("Enter item number: "))

            if number >= 1 and number <= len(found_items):

                print("\n1. Found")
                print("2. Returned")

                status_choice = input("Enter new status: ")

                if status_choice == "1":
                    found_items[number - 1]["status"] = "Found"
                    print("Status updated successfully.")

                elif status_choice == "2":

                    found_items[number - 1]["status"] = "Returned"
                    print("Status updated successfully.")

                else:

                    print("Invalid status choice.")

                print("Status updated successfully.")

            else:
                print("Invalid item number.")

    else:
        print("Invalid choice.")


# MAIN PROGRAM
while True:

    print("\n")
    print("==============================================")
    print(" CAMPUS LOST AND FOUND MANAGEMENT SYSTEM")
    print("==============================================")

    print("1. Report Lost Item")
    print("2. Report Found Item")
    print("3. View Lost Items")
    print("4. View Found Items")
    print("5. Search Item")
    print("6. Find Possible Match")
    print("7. Update Item Status")
    print("8. Exit")

    print("==============================================")

    choice = input("Enter your choice: ")

    if choice == "1":

        report_lost_item()

    elif choice == "2":

        report_found_item()

    elif choice == "3":

        view_lost_items()

    elif choice == "4":

        view_found_items()

    elif choice == "5":

        search_item()

    elif choice == "6":

        find_match()

    elif choice == "7":

        update_status()

    elif choice == "8":

        print("\nThank you for using the Campus Lost and Found")
        print("Management System.")
        print("Program ended.")

        break

    else:

        print("\nInvalid choice. Please enter 1 to 8.")