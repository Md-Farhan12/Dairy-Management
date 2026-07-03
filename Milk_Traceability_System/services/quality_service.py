# services/quality_service.py

from datetime import datetime

from utils.file_handler import load_data, save_data
from utils.id_generator import generate_quality_id

BATCH_FILE = "database/milk_batches.json"
QUALITY_FILE = "database/quality_reports.json"


def quality_check():
    """Perform quality testing on a milk batch"""

    print("\n========== Quality Testing ==========")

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

    fat = float(input("Enter Fat %: "))
    snf = float(input("Enter SNF %: "))
    temperature = input("Enter Temperature (e.g. 4°C): ")

    if fat >= 4.0 and snf >= 8.5:
        quality = "Excellent"
    elif fat >= 3.5 and snf >= 8.0:
        quality = "Good"
    else:
        quality = "Poor"

    report = {
        "report_id": generate_quality_id(),
        "batch_id": batch_id,
        "fat_percent": fat,
        "snf_percent": snf,
        "temperature": temperature,
        "quality": quality,
        "test_date": datetime.now().strftime("%Y-%m-%d")
    }

    reports = load_data(QUALITY_FILE)
    reports.append(report)
    save_data(QUALITY_FILE, reports)

    batch_found["status"] = "Quality Checked"
    save_data(BATCH_FILE, batches)

    print("\nQuality Test Completed Successfully")
    print("Quality:", quality)


def view_quality_reports():
    """Display all quality reports"""

    reports = load_data(QUALITY_FILE)

    print("\n========== Quality Reports ==========")

    if not reports:
        print("No reports found.")
        return

    for report in reports:
        print("-" * 50)
        print("Report ID   :", report["report_id"])
        print("Batch ID    :", report["batch_id"])
        print("Fat %       :", report["fat_percent"])
        print("SNF %       :", report["snf_percent"])
        print("Temperature :", report["temperature"])
        print("Quality     :", report["quality"])
        print("Test Date   :", report["test_date"])

    print("-" * 50)


def search_quality_report():
    """Search report by Batch ID"""

    batch_id = input("Enter Batch ID: ").upper()

    reports = load_data(QUALITY_FILE)

    for report in reports:
        if report["batch_id"] == batch_id:

            print("\nQuality Report Found")
            print("-" * 40)
            print("Report ID :", report["report_id"])
            print("Batch ID  :", report["batch_id"])
            print("Fat %     :", report["fat_percent"])
            print("SNF %     :", report["snf_percent"])
            print("Temp      :", report["temperature"])
            print("Quality   :", report["quality"])
            print("Date      :", report["test_date"])
            return

    print("Quality report not found.")


def quality_menu():

    while True:

        print("\n========== Quality Menu ==========")
        print("1. Perform Quality Test")
        print("2. View Quality Reports")
        print("3. Search Quality Report")
        print("4. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            quality_check()

        elif choice == "2":
            view_quality_reports()

        elif choice == "3":
            search_quality_report()

        elif choice == "4":
            break

        else:
            print("Invalid choice.")