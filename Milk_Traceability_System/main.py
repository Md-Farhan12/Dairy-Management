# main.py

from auth import login
from menu import main_menu


def main():
    print("=" * 45)
    print("     MILK TRACEABILITY SYSTEM")
    print("=" * 45)

    user = login()

    if user:
        main_menu()
    else:
        print("Exiting program...")


if __name__ == "__main__":
    main()