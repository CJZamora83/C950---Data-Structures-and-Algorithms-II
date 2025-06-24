class Address:
    def __init__(self, idx, name, street_address):
        self.idx = idx
        self.name = name
        self.street_address = street_address

    def __str__(self):
        return f'{self.idx}, {self.name}, {self.street_address}'
