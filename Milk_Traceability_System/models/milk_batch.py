class MilkBatch:
    def __init__(
        self,
        batch_id,
        farmer_id,
        collection_center,
        date,
        quantity_liters,
        fat_percent,
        status="Collected"
    ):
        self.batch_id = batch_id
        self.farmer_id = farmer_id
        self.collection_center = collection_center
        self.date = date
        self.quantity_liters = quantity_liters
        self.fat_percent = fat_percent
        self.status = status

    def to_dict(self):
        return {
            "batch_id": self.batch_id,
            "farmer_id": self.farmer_id,
            "collection_center": self.collection_center,
            "date": self.date,
            "quantity_liters": self.quantity_liters,
            "fat_percent": self.fat_percent,
            "status": self.status
        }

    def __str__(self):
        return (
            f"Batch ID: {self.batch_id}\n"
            f"Farmer ID: {self.farmer_id}\n"
            f"Collection Center: {self.collection_center}\n"
            f"Date: {self.date}\n"
            f"Quantity: {self.quantity_liters} L\n"
            f"Fat %: {self.fat_percent}\n"
            f"Status: {self.status}"
        )