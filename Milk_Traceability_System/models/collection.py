class CollectionCenter:
    def __init__(self, center_id, name, location, manager):
        self.center_id = center_id
        self.name = name
        self.location = location
        self.manager = manager

    def to_dict(self):
        return {
            "center_id": self.center_id,
            "name": self.name,
            "location": self.location,
            "manager": self.manager
        }

    def __str__(self):
        return (
            f"Center ID: {self.center_id}\n"
            f"Name: {self.name}\n"
            f"Location: {self.location}\n"
            f"Manager: {self.manager}"
        )