
# CampusFind - Linked List
# Module F1: Item Record Management

class Node:

    def __init__(self, item):
        self.item = item
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = None
        self.size = 0

    # Insert a new item
    def insert(self, item):

        if self.search(item["id"]) is not None:
            return False

        new_node = Node(item)

        if self.head is None:
            self.head = new_node

        else:
            current = self.head

            while current.next is not None:
                current = current.next

            current.next = new_node

        self.size += 1
        return True

    # Display all items
    def display(self):

        current = self.head
        records = []

        while current is not None:
            records.append(current.item)
            current = current.next

        return records

    # Search item by ID
    def search(self, item_id):

        current = self.head

        while current is not None:

            if current.item["id"] == item_id:
                return current.item

            current = current.next

        return None

    # Update item
    def update(self, item_id, updated_data):

        current = self.head

        while current is not None:

            if current.item["id"] == item_id:

                for key, value in updated_data.items():
                    if key != "id" and key in current.item:
                        current.item[key] = value

                return True

            current = current.next

        return False

    # Delete item
    def delete(self, item_id):

        current = self.head
        previous = None

        while current is not None:

            if current.item["id"] == item_id:

                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                deleted_item = current.item
                current.next = None
                self.size -= 1

                return deleted_item

            previous = current
            current = current.next

        return None

    # Count active items
    def count(self):
        return self.size
