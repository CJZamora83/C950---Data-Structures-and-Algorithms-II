# A. Develop A Hash Table
import csv


class HashTable:
    def __init__(self, initial_capacity=41):
        self.table = []
        for i in range(initial_capacity):
            self.table.append([])

    def insert(self, item):
        idx = item.hash_index
        self.table[idx].append((idx, item))

    def hash_generator(self, pkg_id):
        return hash(pkg_id) % len(self.table)

    # B. Create a lookup function
    def lookup_by_id(self, pkg_id):
        # find bucket list with that Package ID
        idx = self.hash_generator(pkg_id)
        for (key, value) in enumerate(self.table[idx]):
            if key == pkg_id:
                return value

    def lookup_by_index(self, idx):
        bucket = self.table[idx]
        # print(bucket[0][1])
        return bucket[0][1]

    def lookup_address(self, i):
        if i >= len(self.table) or self.table[i] is None:
            raise IndexError(f"Index {i} is out of bounds or empty.")

        for key, value in self.table[i]:
            if key == value.id:
                return value.street_address

    # def print_all(self):
    #     for i, bucket in enumerate(self.table):
    #         if bucket:
    #             print(f"Bucket {i}:")
    #             for key, value in bucket:
    #                 print(f"  Key: {key}, Value: {value}")
    #         else:
    #             print(f"Bucket {i}: Empty")

    def update(self, item):
        idx = item.hash_index
        for idx, (key, value) in enumerate(self.table[idx]):
            if key == item.id:
                self.table[idx] = (key, item)
                return

    def remove(self, key):
        i = hash(key) % len(self.table)
        bucket = self.table[i]
        if bucket:
            for idx, (k, v) in enumerate(bucket):
                if k == key:
                    del bucket[idx]
                    print(f"Key '{key}' removed.")
                    return True
        print(f"Key '{key}' not found.")
        return False
