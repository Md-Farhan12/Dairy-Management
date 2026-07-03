class Farmer:
    def __init__(self, farmer_id, name, village, phone):
        self.farmer_id = farmer_id
        self.name = name
        self.village = village
        self.phone = phone

    def to_dict(self):
        return {
            "farmer_id": self.farmer_id,
            "name": self.name,
            "village": self.village,
            "phone": self.phone
        }

    def __str__(self):
        return (
            f"Farmer ID: {self.farmer_id}\n"
            f"Name: {self.name}\n"
            f"Village: {self.village}\n"
            f"Phone: {self.phone}"
        )