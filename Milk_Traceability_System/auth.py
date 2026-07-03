# auth.py

def login():
    """Simple Login System"""

    USERS = {
        "farmer": "1234",
        "collection": "1234",
        "quality": "1234",
        "dairy": "1234",
        "admin": "admin"
    }

    print("\n===================================")
    print("      MILK TRACEABILITY SYSTEM")
    print("===================================")

    username = input("Username: ").lower()
    password = input("Password: ")

    if username in USERS and USERS[username] == password:
        print("\nLogin Successful!")
        print(f"Welcome, {username.capitalize()}!")
        return username

    print("\nInvalid Username or Password.")
    return None