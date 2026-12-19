
class ItemRecord:

    def __init__(
        self,
        item_id,
        user_id,
        item_name,
        category,
        description,
        location,
        item_date,
        report_type,
        status,
        image_url=None
    ):

        self.item_id = item_id
        self.user_id = user_id
        self.item_name = item_name
        self.category = category
        self.description = description
        self.location = location
        self.item_date = item_date
        self.report_type = report_type
        self.status = status
        self.image_url = image_url

    def display_details(self):

        return {
            "id": self.item_id,
            "user_id": self.user_id,
            "item_name": self.item_name,
            "category": self.category,
            "description": self.description,
            "location": self.location,
            "item_date": self.item_date,
            "report_type": self.report_type,
            "status": self.status,
            "image_url": self.image_url
        }

    def update_status(self, new_status):

        valid_status = [
            "Lost",
            "Unclaimed",
            "Matched",
            "Returned"
        ]

        if new_status in valid_status:
            self.status = new_status
            return True

        else:
            return False
