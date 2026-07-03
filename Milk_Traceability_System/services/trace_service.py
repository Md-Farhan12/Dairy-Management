# services/trace_service.py

from utils.file_handler import load_data

FARMER_FILE = "database/farmers.json"
BATCH_FILE = "database/milk_batches.json"
QUALITY_FILE = "database/quality_reports.json"
PROCESS_FILE = "database/processed_milk.json"
PRODUCT_FILE = "database/packaged_products.json"


def trace_batch():
    """Trace a milk batch from farmer to packaged product"""

    print("\n========== Milk Traceability ==========")

    batch_id = input("Enter Batch ID: ").upper()

    farmers = load_data(FARMER_FILE)
    batches = load_data(BATCH_FILE)
    reports = load_data(QUALITY_FILE)
    processes = load_data(PROCESS_FILE)
    products = load_data(PRODUCT_FILE)

    batch = next((b for b in batches if b["batch_id"] == batch_id), None)

    if batch is None:
        print("Batch not found.")
        return

    farmer = next(
        (f for f in farmers if f["farmer_id"] == batch["farmer_id"]),
        None
    )

    report = next(
        (r for r in reports if r["batch_id"] == batch_id),
        None
    )

    process = next(
        (p for p in processes if p["batch_id"] == batch_id),
        None
    )

    product = next(
        (p for p in products if p["batch_id"] == batch_id),
        None
    )

    print("\n========== TRACEABILITY REPORT ==========")

    print("\n----- Farmer Details -----")
    if farmer:
        print("Farmer ID :", farmer["farmer_id"])
        print("Name      :", farmer["name"])
        print("Village   :", farmer["village"])
        print("Phone     :", farmer["phone"])
    else:
        print("No farmer information available.")

    print("\n----- Milk Batch -----")
    print("Batch ID          :", batch["batch_id"])
    print("Collection Center :", batch["collection_center"])
    print("Collection Date   :", batch["date"])
    print("Quantity          :", batch["quantity_liters"], "L")
    print("Fat %             :", batch["fat_percent"])
    print("Status            :", batch["status"])

    print("\n----- Quality Report -----")
    if report:
        print("Report ID   :", report["report_id"])
        print("Fat %       :", report["fat_percent"])
        print("SNF %       :", report["snf_percent"])
        print("Temperature :", report["temperature"])
        print("Quality     :", report["quality"])
        print("Test Date   :", report["test_date"])
    else:
        print("Quality test not available.")

    print("\n----- Processing -----")
    if process:
        print("Process ID   :", process["process_id"])
        print("Process Type :", process["process_type"])
        print("Plant        :", process["plant"])
        print("Process Date :", process["process_date"])
        print("Status       :", process["status"])
    else:
        print("Processing information not available.")

    print("\n----- Packaged Product -----")
    if product:
        print("Product ID       :", product["product_id"])
        print("Product Name     :", product["product_name"])
        print("Pack Size        :", product["pack_size"])
        print("Manufacture Date :", product["manufacture_date"])
        print("Expiry Date      :", product["expiry_date"])
    else:
        print("Product has not been packaged yet.")

    print("\n========== END OF REPORT ==========")


def trace_product():
    """Trace using Product ID"""

    print("\n========== Trace by Product ID ==========")

    product_id = input("Enter Product ID: ").upper()

    products = load_data(PRODUCT_FILE)

    product = next(
        (p for p in products if p["product_id"] == product_id),
        None
    )

    if product is None:
        print("Product not found.")
        return

    print("\nBatch linked with this product:", product["batch_id"])

    batch_id = product["batch_id"]

    farmers = load_data(FARMER_FILE)
    batches = load_data(BATCH_FILE)

    batch = next(
        (b for b in batches if b["batch_id"] == batch_id),
        None
    )

    if batch:
        farmer = next(
            (f for f in farmers if f["farmer_id"] == batch["farmer_id"]),
            None
        )

        print("\nFarmer Name :", farmer["name"] if farmer else "Unknown")
        print("Batch ID    :", batch["batch_id"])
        print("Status      :", batch["status"])


def trace_menu():

    while True:

        print("\n========== Traceability Menu ==========")
        print("1. Trace by Batch ID")
        print("2. Trace by Product ID")
        print("3. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            trace_batch()

        elif choice == "2":
            trace_product()

        elif choice == "3":
            break

        else:
            print("Invalid choice.")