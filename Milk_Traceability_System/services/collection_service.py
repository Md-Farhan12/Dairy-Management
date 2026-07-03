# services/collection_service.py

from datetime import datetime

from models.milk_batch import MilkBatch
from utils.file_handler import load_data, save_data
from utils.id_generator import generate_batch_id
from utils.validator import validate_quantity, validate_fat_percent

FARMER_FILE = "database/farmers.json"
BATCH_FILE = "database/milk_batches.json"
CENTER_FILE = "database/collection_centers.json"


def collect_milk():
    """Collect milk from a farmer"""

    print("\n========== Milk Collection ==========")

    farmer_id = input("Enter Farmer ID: ").upper()

    farmers = load_data(FARMER_FILE)

    farmer_exists = False

    for farmer in farmers:
        if farmer["farmer_id"] == farmer_id:
            farmer_exists = True
            break

    if not farmer_exists:
        print("Farmer not found.")
        return

    centers = load_data(CENTER_FILE)

    print("\nAvailable Collection Centers")
    for center in centers:
        print(center["center_id"], "-", center["name"])

    center_id = input("Enter Collection Center ID: ").upper()

    valid_center = False

    for center in centers:
        if center["center_id"] == center_id:
            valid_center = True
            break

    if not valid_center:
        print("Invalid Collection Center.")
        return

    quantity = input("Enter Quantity (Liters): ")

    if not validate_quantity(quantity):
        print("Invalid quantity.")
        return

    fat = input("Enter Fat Percentage: ")

    if not validate_fat_percent(fat):
        print("Invalid fat percentage.")
        return

    batch = MilkBatch(
        batch_id=generate_batch_id(),
        farmer_id=farmer_id,
        collection_center=center_id,
        date=datetime.now().strftime("%Y-%m-%d"),
        quantity_liters=float(quantity),
        fat_percent=float(fat),
        status="Collected"
    )

    batches = load_data(BATCH_FILE)
    batches.append(batch.to_dict())
    save_data(BATCH_FILE, batches)

    print("\nMilk collected successfully.")
    print("Batch ID:", batch.batch_id)


def view_batches():
    """View all milk batches"""

    batches = load_data(BATCH_FILE)

    print("\n========== Milk Batches ==========")

    if not batches:
        print("No batches available.")
        return

    for batch in batches:
        print("-" * 50)
        print("Batch ID          :", batch["batch_id"])
        print("Farmer ID         :", batch["farmer_id"])
        print("Collection Center :", batch["collection_center"])
        print("Date              :", batch["date"])
        print("Quantity          :", batch["quantity_liters"], "L")
        print("Fat %             :", batch["fat_percent"])
        print("Status            :", batch["status"])

    print("-" * 50)


def search_batch():
    """Search milk batch"""

    batch_id = input("Enter Batch ID: ").upper()

    batches = load_data(BATCH_FILE)

    for batch in batches:

        if batch["batch_id"] == batch_id:

            print("\nBatch Found")
            print("-" * 40)
            print("Batch ID :", batch["batch_id"])
            print("Farmer   :", batch["farmer_id"])
            print("Center   :", batch["collection_center"])
            print("Date     :", batch["date"])
            print("Quantity :", batch["quantity_liters"], "L")
            print("Fat %    :", batch["fat_percent"])
            print("Status   :", batch["status"])
            return

    print("Batch not found.")


def update_batch_status():
    """Update status of a milk batch"""

    batch_id = input("Enter Batch ID: ").upper()

    batches = load_data(BATCH_FILE)

    for batch in batches:

        if batch["batch_id"] == batch_id:

            print("\nCurrent Status:", batch["status"])

            new_status = input("Enter New Status: ")

            batch["status"] = new_status

            save_data(BATCH_FILE, batches)

            print("Status updated successfully.")
            return

    print("Batch not found.")


def collection_menu():

    while True:

        print("\n========== Collection Menu ==========")
        print("1. Collect Milk")
        print("2. View Milk Batches")
        print("3. Search Batch")
        print("4. Update Batch Status")
        print("5. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            collect_milk()

        elif choice == "2":
            view_batches()

        elif choice == "3":
            search_batch()

        elif choice == "4":
            update_batch_status()

        elif choice == "5":
            break

        else:
            print("Invalid choice.")