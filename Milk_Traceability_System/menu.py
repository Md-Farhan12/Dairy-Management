# menu.py

from services.farmer_service import farmer_menu
from services.collection_service import collection_menu
from services.quality_service import quality_menu
from services.processing_service import processing_menu
from services.packaging_service import packaging_menu
from services.trace_service import trace_menu
from reports.report_generator import report_menu


def main_menu():
    while True:
        print("\n===================================")
        print("     MILK TRACEABILITY SYSTEM")
        print("===================================")
        print("1. Farmer Management")
        print("2. Milk Collection")
        print("3. Quality Testing")
        print("4. Milk Processing")
        print("5. Milk Packaging")
        print("6. Trace Milk")
        print("7. Reports")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            farmer_menu()

        elif choice == "2":
            collection_menu()

        elif choice == "3":
            quality_menu()

        elif choice == "4":
            processing_menu()

        elif choice == "5":
            packaging_menu()

        elif choice == "6":
            trace_menu()

        elif choice == "7":
            report_menu()

        elif choice == "8":
            print("\nThank you for using the Milk Traceability System.")
            break

        else:
            print("Invalid choice! Please try again.")