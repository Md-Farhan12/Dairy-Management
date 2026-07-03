# reports/report_generator.py

from utils.file_handler import load_data

FARMER_FILE = "database/farmers.json"
BATCH_FILE = "database/milk_batches.json"
QUALITY_FILE = "database/quality_reports.json"
PROCESS_FILE = "database/processed_milk.json"
PRODUCT_FILE = "database/packaged_products.json"


def summary_report():
    """Display summary statistics"""

    farmers = load_data(FARMER_FILE)
    batches = load_data(BATCH_FILE)
    reports = load_data(QUALITY_FILE)
    processes = load_data(PROCESS_FILE)
    products = load_data(PRODUCT_FILE)

    print("\n========== SYSTEM SUMMARY ==========")
    print(f"Total Farmers           : {len(farmers)}")
    print(f"Total Milk Batches      : {len(batches)}")
    print(f"Quality Reports         : {len(reports)}")
    print(f"Processed Milk Records  : {len(processes)}")
    print(f"Packaged Products       : {len(products)}")
    print("====================================")


def farmer_report():
    """Display all farmers"""

    farmers = load_data(FARMER_FILE)

    print("\n========== FARMER REPORT ==========")

    if not farmers:
        print("No farmers found.")
        return

    for farmer in farmers:
        print("-" * 40)
        print("Farmer ID :", farmer["farmer_id"])
        print("Name      :", farmer["name"])
        print("Village   :", farmer["village"])
        print("Phone     :", farmer["phone"])


def batch_report():
    """Display all milk batches"""

    batches = load_data(BATCH_FILE)

    print("\n========== BATCH REPORT ==========")

    if not batches:
        print("No batches found.")
        return

    for batch in batches:
        print("-" * 40)
        print("Batch ID :", batch["batch_id"])
        print("Farmer ID:", batch["farmer_id"])
        print("Center   :", batch["collection_center"])
        print("Quantity :", batch["quantity_liters"], "L")
        print("Fat %    :", batch["fat_percent"])
        print("Status   :", batch["status"])


def report_menu():
    """Reports Menu"""

    while True:

        print("\n========== REPORT MENU ==========")
        print("1. System Summary")
        print("2. Farmer Report")
        print("3. Milk Batch Report")
        print("4. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            summary_report()

        elif choice == "2":
            farmer_report()

        elif choice == "3":
            batch_report()

        elif choice == "4":
            break

        else:
            print("Invalid choice!")