import datetime


class Truck:
    def __init__(self, depart_time, truck_id, start_address):
        self.capacity = 16
        self.maximum_speed = 18
        self.mileage = float(0.0)
        self.packages = []
        self.delivered = []
        self.start_address = start_address
        self.current_address = start_address
        self.end_address = None
        self.depart_time = depart_time
        self.current_time = depart_time
        self.return_time = None
        self.truck_id = truck_id



