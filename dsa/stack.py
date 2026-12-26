
# CAMPUSFIND - F6 STACK
# LIFO: Last In, First Out

class StackNode:

    def __init__(self, item):
        self.item = item
        self.next = None


class UndoStack:

    def __init__(self):
        self.top = None
        self.size = 0

    # Push deleted record
    def push(self, item):

        new_node = StackNode(item)

        new_node.next = self.top
        self.top = new_node

        self.size += 1

    # Restore latest deleted record
    def pop(self):

        if self.top is None:
            return None

        item = self.top.item
        self.top = self.top.next

        self.size -= 1

        return item

    # View latest deleted record
    def peek(self):

        if self.top is None:
            return None

        return self.top.item

    # Check whether stack is empty
    def is_empty(self):
        return self.top is None

    # Count deleted records
    def count(self):
        return self.size

    # Display stack
    def display(self):

        current = self.top
        records = []

        while current is not None:
            records.append(current.item)
            current = current.next

        return records

def restore_item(item):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO items
            (id, name, category, description, location, date, report_type, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            item["id"],
            item["name"],
            item["category"],
            item.get("description", ""),
            item["location"],
            item["date"],
            item["report_type"],
            item.get("status", "Pending")
        ))

    return True