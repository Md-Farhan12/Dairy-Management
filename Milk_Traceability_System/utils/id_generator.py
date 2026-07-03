from datetime import datetime
import random


def generate_farmer_id():
    return f"F{random.randint(1000, 9999)}"


def generate_batch_id():
    return f"B{datetime.now().strftime('%Y%m%d%H%M%S')}"


def generate_center_id():
    return f"C{random.randint(100, 999)}"


def generate_quality_id():
    return f"Q{random.randint(1000, 9999)}"


def generate_process_id():
    return f"P{random.randint(1000, 9999)}"


def generate_product_id():
    return f"PR{random.randint(1000, 9999)}"