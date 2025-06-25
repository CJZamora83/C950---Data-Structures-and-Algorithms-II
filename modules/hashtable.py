class ChainingHashTable:
    def __init__(self, init_capacity=41):

        # Initialize an empty list to hold the hash table's buckets
        self.table = []
        # Create a number of empty buckets equal to the initial capacity
        for i in range(init_capacity):
            self.table.append([])

    def print_table(self):
        # Print the header for the hash table

        # Iterate over each bucket in the hash table
        for i in range(len(self.table)):
            bucket = self.table[i]
            if bucket:  # Only print the bucket if it's not empty
                print(", ".join(str(key_value[1]) for key_value in bucket))

    def hash_generator(self, key):
        return hash(key) % len(self.table)

    def insert(self, key, item):
        # inserts key-value tuple to hash table
        # Calculate the bucket index by hashing the key and taking the modulus of the hash table's length
        bucket = self.hash_generator(key)
        # Get the bucket list at the calculated index
        bucket_list = self.table[bucket]
        # Check if the key already exists in the bucket list
        for key_value in bucket_list:
            if key_value[0] == key:
                # If the key exists, update its value and return True
                key_value[1] = item
                return True
        # If the key does not exist, append a new key-value pair to the bucket list and return True
        key_value = [key, item]
        bucket_list.append(key_value)
        return True

    def search(self, key):
        # Calculate the bucket index by hashing the key and taking the modulus of the hash table's length
        bucket = self.hash_generator(key)
        # Get the bucket list at the calculated index
        bucket_list = self.table[bucket]
        # Check if the key exists in the bucket list
        for key_value in bucket_list:
            if key_value[0] == key:
                # If the key exists, return its value
                return key_value[1]
        # If the key does not exist, return None
        return None

    def remove(self, key):
        bucket = self.hash_generator(key)
        # Get the bucket list at the calculated index
        bucket_list = self.table[bucket]
        # Check if the key exists in the bucket list
        for key_value in bucket_list:
            if key_value[0] == key:
                # If the key exists, remove the key-value pair from the bucket list and return True
                bucket_list.remove(key_value)
                return True
        # If the key does not exist, return False
        return False
