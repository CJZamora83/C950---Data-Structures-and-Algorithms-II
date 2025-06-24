import datetime


class Package:
    def __init__(self, package_id, address, city, state, zip_code, delivery_deadline, weight, notes):
        self.id = package_id
        self.street_address = address
        self.city = city
        self.state = state
        self.zip_code = zip_code
        self.truck_id = None
        self.delivery_status = 'at the hub'
        self.delivery_time = None
        self.departure_time = None
        self.delivery_deadline = delivery_deadline
        self.weight = weight
        self.notes = notes
        self.hash_index = None

    def update_delivery_status(self, time_change):
        # default, delivery_status is at hub, no departure time
        # first IF condition checks time change is less (i.e. before) delivery time
        if self.id == 9:
            if time_change >= datetime.timedelta(hours=10, minutes=20):
                self.address = "410 S State St"
                self.zip_code = "84111"

        elif self.departure_time is not None:
            if time_change < self.delivery_time:
                self.delivery_status = "En route"

            else:
                self.status == "Delivered"
