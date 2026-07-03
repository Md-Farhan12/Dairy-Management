# services/processing_service.py

from datetime import datetime

from utils.file_handler import load_data, save_data
from utils.id_generator import generate_process_id

BATCH_FILE = "database/milk_batches.json"
PROCESS_FILE = "database/processed_milk.json"


def process_milk():
    """Process a milk batch"""

    print("\n========== Milk Processing ==========")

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

    print("\nProcessing Types")
    print("1. Pasteurization")
    print("2. Homogenization")
    print("3. Standardization")

    choice = input("Select Process Type: ")

    if choice == "1":
        process_type = "Pasteurization"
    elif choice == "2":
        process_type = "Homogenization"
    elif choice == "3":
        process_type = "Standardization"
    else:
        print("Invalid choice.")
        return

    plant = input("Enter Dairy Plant Name: ")

    process = {
        "process_id": generate_process_id(),
        "batch_id": batch_id,
        "process_type": process_type,
        "plant": plant,
        "process_date": datetime.now().strftime("%Y-%m-%d"),
        "status": "Completed"
    }

    processes = load_data(PROCESS_FILE)
    processes.append(process)
    save_data(PROCESS_FILE, processes)

    batch_found["status"] = "Processed"
    save_data(BATCH_FILE, batches)

    print("\nMilk processed successfully.")
    print("Process ID:", process["process_id"])


def view_processed_milk():
    """Display all processed milk records"""

    processes = load_data(PROCESS_FILE)

    print("\n========== Processed Milk ==========")

    if not processes:
        print("No processed records found.")
        return

    for process in processes:
        print("-" * 50)
        print("Process ID   :", process["process_id"])
        print("Batch ID     :", process["batch_id"])
        print("Process Type :", process["process_type"])
        print("Plant        :", process["plant"])
        print("Date         :", process["process_date"])
        print("Status       :", process["status"])

    print("-" * 50)


def search_process():
    """Search processed milk by batch ID"""

    batch_id = input("Enter Batch ID: ").upper()

    processes = load_data(PROCESS_FILE)

    for process in processes:
        if process["batch_id"] == batch_id:

            print("\nProcessing Record Found")
            print("-" * 40)
            print("Process ID :", process["process_id"])
            print("Batch ID   :", process["batch_id"])
            print("Type       :", process["process_type"])
            print("Plant      :", process["plant"])
            print("Date       :", process["process_date"])
            print("Status     :", process["status"])
            return

    print("Processing record not found.")


def processing_menu():

    while True:

        print("\n========== Processing Menu ==========")
        print("1. Process Milk")
        print("2. View Processed Milk")
        print("3. Search Processing Record")
        print("4. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            process_milk()

        elif choice == "2":
            view_processed_milk()

        elif choice == "3":
            search_process()

        elif choice == "4":
            break

        else:
            print("Invalid choice.")