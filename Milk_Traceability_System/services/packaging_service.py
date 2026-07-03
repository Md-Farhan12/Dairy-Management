# services/packaging_service.py

from datetime import datetime, timedelta

from utils.file_handler import load_data, save_data
from utils.id_generator import generate_product_id

BATCH_FILE = "database/milk_batches.json"
PRODUCT_FILE = "database/packaged_products.json"


def package_milk():
    """Package processed milk"""

    print("\n========== Milk Packaging ==========")

    batch_id = input("Enter Batch ID: ").upper()

    batches = load_data(BATCH_FILE)

    batch_found = None

    for batch in batches:
        if batch["batch_id"] == batch_id:
            batch_found = batch
            break

    if batch_found is None:
        print("Batch not found.")
        return

    if batch_found["status"] != "Processed":
        print("Milk must be processed before packaging.")
        return

    print("\nAvailable Products")
    print("1. Toned Milk")
    print("2. Full Cream Milk")
    print("3. Double Toned Milk")
    print("4. Skimmed Milk")

    product_choice = input("Select Product: ")

    if product_choice == "1":
        product_name = "Toned Milk"
    elif product_choice == "2":
        product_name = "Full Cream Milk"
    elif product_choice == "3":
        product_name = "Double Toned Milk"
    elif product_choice == "4":
        product_name = "Skimmed Milk"
    else:
        print("Invalid product.")
        return

    print("\nPack Sizes")
    print("1. 500 ml")
    print("2. 1 L")
    print("3. 2 L")

    size_choice = input("Select Pack Size: ")

    if size_choice == "1":
        pack_size = "500 ml"
    elif size_choice == "2":
        pack_size = "1 L"
    elif size_choice == "3":
        pack_size = "2 L"
    else:
        print("Invalid pack size.")
        return

    manufacture_date = datetime.now().strftime("%Y-%m-%d")
    expiry_date = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")

    product = {
        "product_id": generate_product_id(),
        "batch_id": batch_id,
        "product_name": product_name,
        "pack_size": pack_size,
        "manufacture_date": manufacture_date,
        "expiry_date": expiry_date
    }

    products = load_data(PRODUCT_FILE)
    products.append(product)
    save_data(PRODUCT_FILE, products)

    batch_found["status"] = "Packaged"
    save_data(BATCH_FILE, batches)

    print("\nMilk packaged successfully.")
    print("Product ID:", product["product_id"])


def view_products():
    """Display all packaged products"""

    products = load_data(PRODUCT_FILE)

    print("\n========== Packaged Products ==========")

    if not products:
        print("No products found.")
        return

    for product in products:
        print("-" * 50)
        print("Product ID       :", product["product_id"])
        print("Batch ID         :", product["batch_id"])
        print("Product Name     :", product["product_name"])
        print("Pack Size        :", product["pack_size"])
        print("Manufacture Date :", product["manufacture_date"])
        print("Expiry Date      :", product["expiry_date"])

    print("-" * 50)


def search_product():
    """Search packaged product"""

    product_id = input("Enter Product ID: ").upper()

    products = load_data(PRODUCT_FILE)

    for product in products:
        if product["product_id"] == product_id:

            print("\nProduct Found")
            print("-" * 40)
            print("Product ID :", product["product_id"])
            print("Batch ID   :", product["batch_id"])
            print("Name       :", product["product_name"])
            print("Pack Size  :", product["pack_size"])
            print("MFG Date   :", product["manufacture_date"])
            print("Expiry     :", product["expiry_date"])
            return

    print("Product not found.")


def packaging_menu():

    while True:

        print("\n========== Packaging Menu ==========")
        print("1. Package Milk")
        print("2. View Products")
        print("3. Search Product")
        print("4. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            package_milk()

        elif choice == "2":
            view_products()

        elif choice == "3":
            search_product()

        elif choice == "4":
            break

        else:
            print("Invalid choice.")