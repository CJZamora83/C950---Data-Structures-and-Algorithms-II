import datetime


class Package:

    def __init__(self, pid, street, city, state, zipcode, deadline, weight, notes, status='At Hub', departure_time=None,
                 delivery_time=None, truck_id=None):
        self.delivery_time = delivery_time
        self.departure_time = departure_time
        self.pid = pid
        self.street_address = street
        self.city = city
        self.state = state
        self.zipcode = zipcode
        self.delivery_deadline = deadline
        self.weight = weight
        self.notes = notes
        self.status = status
        self.truckID = truck_id

    def update_status(self, time_change):
        # method updates package status based on current time
        # If the delivery time of the package is None, set the status to "At the hub"
        if self.delivery_time is None:
            self.status = "At the hub"
        # If the current time is before the departure time of the package, set the status to "At the hub"
        elif time_change < self.departure_time:
            self.status = "At the hub"
        # If the current time is before the delivery time of the package, set the status to "En route"
        elif time_change < self.delivery_time:
            self.status = "En route"
        # If the current time is after the delivery time of the package, set the status to "Delivered"
        else:
            self.status = "Delivered"
        # If the package ID is 9, update the street and zip code based on the current time
        if self.ID == 9:
            if time_change > datetime.timedelta(hours=10, minutes=20):
                self.street_address = "410 S State St"
                self.zipcode = "84111"
            else:
                self.street_address = "300 State St"
                self.zipcode = "84103"

    def __str__(self):
        return (
                f"ID: %s \t "
                f"Address: %-20s \t "
                f"City: %s \t "
                f"State: %s \t "
                f"Zip: %s \t "
                f"Deadline: %s \t "
                f"Weight: %s \t "
                f"Status: %s \t "
                f"Departure Time: %s \t "
                f"Delivery Time: %s" %
                (
                self.pid, self.street_address, self.city, self.state, self.zipcode, self.delivery_deadline, self.weight,
                self.status,
                self.departure_time, self.delivery_time))
