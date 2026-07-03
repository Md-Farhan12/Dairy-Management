import re


def validate_phone(phone):
    """Check if phone number is valid."""
    pattern = r"^[6-9]\d{9}$"
    return re.match(pattern, phone) is not None


def validate_quantity(quantity):
    """Milk quantity must be greater than zero."""
    try:
        return float(quantity) > 0
    except ValueError:
        return False


def validate_fat_percent(fat):
    """Milk fat percentage should be between 0 and 10."""
    try:
        fat = float(fat)
        return 0 <= fat <= 10
    except ValueError:
        return False


def validate_name(name):
    """Name should contain only letters and spaces."""
    return name.replace(" ", "").isalpha()


def validate_not_empty(value):
    """Check if input is not empty."""
    return str(value).strip() != ""