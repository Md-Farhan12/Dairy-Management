class Dairy:
    def __init__(
        self,
        process_id,
        batch_id,
        process_type,
        plant,
        process_date,
        status
    ):
        self.process_id = process_id
        self.batch_id = batch_id
        self.process_type = process_type
        self.plant = plant
        self.process_date = process_date
        self.status = status

    def to_dict(self):
        return {
            "process_id": self.process_id,
            "batch_id": self.batch_id,
            "process_type": self.process_type,
            "plant": self.plant,
            "process_date": self.process_date,
            "status": self.status
        }

    def __str__(self):
        return (
            f"Process ID: {self.process_id}\n"
            f"Batch ID: {self.batch_id}\n"
            f"Process Type: {self.process_type}\n"
            f"Plant: {self.plant}\n"
            f"Process Date: {self.process_date}\n"
            f"Status: {self.status}"
        )