# services/farmer_service.py

from models.farmer import Farmer
from utils.file_handler import load_data, save_data
from utils.id_generator import generate_farmer_id
from utils.validator import validate_name, validate_phone

FARMER_FILE = "database/farmers.json"


def add_farmer():
    """Add a new farmer"""

    print("\n====== Add Farmer ======")

    name = input("Enter Farmer Name: ")
    village = input("Enter Village: ")
    phone = input("Enter Phone Number: ")

    if not validate_name(name):
        print("Invalid farmer name!")
        return

    if not validate_phone(phone):
        print("Invalid phone number!")
        return

    farmer = Farmer(
        generate_farmer_id(),
        name,
        village,
        phone
    )

    farmers = load_data(FARMER_FILE)
    farmers.append(farmer.to_dict())
    save_data(FARMER_FILE, farmers)

    print("\nFarmer added successfully!")
    print("Farmer ID:", farmer.farmer_id)


def view_farmers():
    """Display all farmers"""

    farmers = load_data(FARMER_FILE)

    print("\n====== Farmer List ======")

    if not farmers:
        print("No farmers found.")
        return

    for farmer in farmers:
        print("-" * 40)
        print("Farmer ID :", farmer["farmer_id"])
        print("Name      :", farmer["name"])
        print("Village   :", farmer["village"])
        print("Phone     :", farmer["phone"])

    print("-" * 40)


def search_farmer():
    """Search farmer by ID"""

    farmer_id = input("Enter Farmer ID: ").upper()

    farmers = load_data(FARMER_FILE)

    for farmer in farmers:
        if farmer["farmer_id"] == farmer_id:
            print("\nFarmer Found")
            print("-" * 30)
            print("Farmer ID :", farmer["farmer_id"])
            print("Name      :", farmer["name"])
            print("Village   :", farmer["village"])
            print("Phone     :", farmer["phone"])
            return

    print("Farmer not found.")


def update_farmer():
    """Update farmer details"""

    farmer_id = input("Enter Farmer ID to update: ").upper()

    farmers = load_data(FARMER_FILE)

    for farmer in farmers:

        if farmer["farmer_id"] == farmer_id:

            print("\nLeave blank to keep old value.\n")

            name = input(f"Name ({farmer['name']}): ")
            village = input(f"Village ({farmer['village']}): ")
            phone = input(f"Phone ({farmer['phone']}): ")

            if name:
                if validate_name(name):
                    farmer["name"] = name
                else:
                    print("Invalid name.")

            if village:
                farmer["village"] = village

            if phone:
                if validate_phone(phone):
                    farmer["phone"] = phone
                else:
                    print("Invalid phone.")

            save_data(FARMER_FILE, farmers)

            print("Farmer updated successfully.")
            return

    print("Farmer not found.")


def delete_farmer():
    """Delete farmer"""

    farmer_id = input("Enter Farmer ID to delete: ").upper()

    farmers = load_data(FARMER_FILE)

    updated = [f for f in farmers if f["farmer_id"] != farmer_id]

    if len(updated) == len(farmers):
        print("Farmer not found.")
        return

    save_data(FARMER_FILE, updated)

    print("Farmer deleted successfully.")


def farmer_menu():
    """Farmer Service Menu"""

    while True:

        print("\n========== Farmer Menu ==========")
        print("1. Add Farmer")
        print("2. View Farmers")
        print("3. Search Farmer")
        print("4. Update Farmer")
        print("5. Delete Farmer")
        print("6. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_farmer()

        elif choice == "2":
            view_farmers()

        elif choice == "3":
            search_farmer()

        elif choice == "4":
            update_farmer()

        elif choice == "5":
            delete_farmer()

        elif choice == "6":
            break

        else:
            print("Invalid choice!")