
# CAMPUSFIND - F2 HASH TABLE
# Collision handling: Separate Chaining

class HashTable:

    def __init__(self, capacity=10):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]
        self.size = 0
        self.comparisons = 0

    # Normalize keys for exact lookup
    def normalize(self, key):
        return str(key).strip().casefold()

    # Hash function
    def hash_function(self, key):

        key = self.normalize(key)
        hash_value = 0

        for character in key:
            hash_value = (
                hash_value * 31 + ord(character)
            ) % self.capacity

        return hash_value

    # Insert or update a key-value pair
    def insert(self, key, value):

        normalized_key = self.normalize(key)
        index = self.hash_function(key)

        bucket = self.buckets[index]

        for entry in bucket:

            if entry[0] == normalized_key:
                entry[1] = value
                return "Updated"

        bucket.append([normalized_key, value])
        self.size += 1

        return "Inserted"

    # Search for an exact key
    def search(self, key):

        normalized_key = self.normalize(key)
        index = self.hash_function(key)

        bucket = self.buckets[index]

        for entry in bucket:

            self.comparisons += 1

            if entry[0] == normalized_key:
                return entry[1]

        return None

    # Delete a key
    def delete(self, key):

        normalized_key = self.normalize(key)
        index = self.hash_function(key)

        bucket = self.buckets[index]

        for i, entry in enumerate(bucket):

            if entry[0] == normalized_key:
                del bucket[i]
                self.size -= 1
                return True

        return False

    # Display the hash table
    def display(self):

        for index, bucket in enumerate(self.buckets):
            print(index, ":", bucket)

    # Return total stored entries
    def count(self):
        return self.size
