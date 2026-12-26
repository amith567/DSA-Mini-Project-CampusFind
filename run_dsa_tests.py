
# CAMPUSFIND - LINKED LIST TESTING

from dsa.linked_list import LinkedList

# Create Linked List
items = LinkedList()

# Sample item 1
item1 = {
    "id": 101,
    "name": "College ID Card",
    "category": "ID Card",
    "description": "Blue college ID card",
    "location": "Library",
    "date": "2026-12-26",
    "report_type": "Lost",
    "status": "Pending"
}

# Sample item 2
item2 = {
    "id": 102,
    "name": "Python Book",
    "category": "Book",
    "description": "Python programming book",
    "location": "Classroom",
    "date": "2026-12-26",
    "report_type": "Found",
    "status": "Available"
}

# 1. INSERT
print("\n1. INSERT ITEMS")

items.insert(item1)
items.insert(item2)

# 2. DISPLAY
print("\n2. DISPLAY ALL ITEMS")

for item in items.display():
    print(item["id"], "-", item["name"])

# 3. SEARCH
print("\n3. SEARCH ITEM")

result = items.search(101)
print(result)

# 4. UPDATE
print("\n4. UPDATE ITEM")

items.update(101, {"name": "Student ID Card"})
print(items.search(101))

# 5. DELETE
print("\n5. DELETE ITEM")

deleted = items.delete(102)
print("Deleted:", deleted["name"] if deleted else "Not found")

# 6. FINAL COUNT
print("\n6. FINAL RESULT")

for item in items.display():
    print(item["id"], "-", item["name"])

print("Total active items:", items.count())


# F2 - LINEAR SEARCH TEST

from dsa.searching import linear_search, linear_search_by_id

print("\n--- F2 LINEAR SEARCH ---")

# Search by item name
results = linear_search(items.display(), "Student")

for result in results:
    print("Found:", result["name"])

# Search by category
results = linear_search(items.display(), "ID Card", "category")

for result in results:
    print("Category match:", result["name"])

# Search by ID
result = linear_search_by_id(items.display(), 101)

print("ID Search:", result["name"] if result else "Not found")


# F2 - HASH TABLE TEST

from dsa.hash_table import HashTable

print("\n--- F2 HASH TABLE TEST ---")

# Create two separate hash tables
id_table = HashTable(capacity=5)
name_table = HashTable(capacity=5)

# Insert all active records
for item in items.display():

    id_table.insert(item["id"], item)
    name_table.insert(item["name"], item)

# 1. Search by ID
print("\n1. SEARCH BY ID")

result = id_table.search(101)

if result:
    print("Found:", result["name"])
else:
    print("Item not found")

# 2. Search by normalized name
print("\n2. SEARCH BY NAME")

result = name_table.search("  STUDENT ID CARD  ")

if result:
    print("Found:", result["name"])
else:
    print("Item not found")

# 3. Test collision handling
print("\n3. COLLISION TEST")

collision_table = HashTable(capacity=1)

collision_table.insert("101", "College ID Card")
collision_table.insert("102", "Python Book")
collision_table.insert("103", "Water Bottle")

collision_table.display()

print("Collision entries:", collision_table.count())

# 4. Test missing key
print("\n4. MISSING KEY TEST")

result = id_table.search(999)

print("Missing key result:", result)

print("\nHash Table testing completed!")


# F3 - SORTING ALGORITHMS TEST

from dsa.sorting import bubble_sort, insertion_sort

print("\n--- F3 SORTING ALGORITHMS ---")

# Sample records for sorting
sample_records = [
    {"id": 1, "name": "Python Book", "date": "2026-12-20"},
    {"id": 2, "name": "College ID Card", "date": "2026-12-10"},
    {"id": 3, "name": "Water Bottle", "date": "2026-12-25"},
    {"id": 4, "name": "Notebook", "date": "2026-12-15"}
]

# 1. Bubble Sort
print("\n1. BUBBLE SORT")

bubble_result = bubble_sort(
    sample_records,
    key="date"
)

for item in bubble_result:
    print(item["date"], "-", item["name"])

# 2. Insertion Sort
print("\n2. INSERTION SORT")

insertion_result = insertion_sort(
    sample_records,
    key="date"
)

for item in insertion_result:
    print(item["date"], "-", item["name"])

# 3. Reverse sorting
print("\n3. LATEST ITEMS FIRST")

latest = bubble_sort(
    sample_records,
    key="date",
    reverse=True
)

for item in latest:
    print(item["date"], "-", item["name"])

print("\nF3 testing completed!")


# F4 - POTENTIAL MATCHING TEST

from dsa.matching import (
    build_category_index,
    suggest_matches
)

print("\n--- F4 POTENTIAL MATCHING TEST ---")

# Sample found items
found_items = [

    {
        "id": 201,
        "name": "Blue Water Bottle",
        "category": "Bottle",
        "location": "Library",
        "date": "2026-12-26",
        "report_type": "Found",
        "status": "Pending"
    },

    {
        "id": 202,
        "name": "Black Wallet",
        "category": "Wallet",
        "location": "Canteen",
        "date": "2026-12-25",
        "report_type": "Found",
        "status": "Pending"
    },

    {
        "id": 203,
        "name": "Water Bottle",
        "category": "Bottle",
        "location": "Library",
        "date": "2026-12-26",
        "report_type": "Found",
        "status": "Pending"
    }
]

# Sample lost item
lost_item = {
    "id": 301,
    "name": "Blue Bottle",
    "category": "Bottle",
    "location": "Library",
    "date": "2026-12-26",
    "report_type": "Lost",
    "status": "Pending"
}

# Build category hash table
category_index = build_category_index(found_items)

print("\n1. CATEGORY INDEX CREATED")
print("Found items indexed by category.")

# Find matching suggestions
print("\n2. MATCH SUGGESTIONS")

results = suggest_matches(
    lost_item,
    category_index
)

if results:

    for result in results:

        item = result["item"]

        print("\nSuggested item:", item["name"])
        print("Item ID:", item["id"])
        print("Match reasons:", ", ".join(result["reasons"]))
        print("Matching rules:", result["score"])

else:
    print("No potential matches found.")

# Test no-match case
print("\n3. NO MATCH TEST")

missing_item = {
    "name": "Laptop",
    "category": "Electronics",
    "location": "Classroom",
    "date": "2026-12-26",
    "report_type": "Lost"
}

missing_results = suggest_matches(
    missing_item,
    category_index
)

print("Suggestions:", len(missing_results))

print("\nF4 testing completed!")


# F5 - CLAIM QUEUE TEST

from dsa.queue import ClaimQueue, process_claim

print("\n--- F5 CLAIM QUEUE TEST ---")

# Sample found items
found_items = [
    {
        "id": 401,
        "name": "College ID Card",
        "status": "Found"
    },
    {
        "id": 402,
        "name": "Python Book",
        "status": "Found"
    }
]

# Create queue
claim_queue = ClaimQueue()

# 1. Submit claims
print("\n1. SUBMIT CLAIMS")

claim1 = {
    "claim_id": 1,
    "item_id": 401,
    "claimant": "Student A",
    "status": "Pending"
}

claim2 = {
    "claim_id": 2,
    "item_id": 402,
    "claimant": "Student B",
    "status": "Pending"
}

claim3 = {
    "claim_id": 3,
    "item_id": 401,
    "claimant": "Student C",
    "status": "Pending"
}

claim_queue.enqueue(claim1)
claim_queue.enqueue(claim2)
claim_queue.enqueue(claim3)

print("Total pending claims:", claim_queue.count())

# 2. Display queue
print("\n2. PENDING CLAIMS")

for claim in claim_queue.display():
    print(claim)

# 3. FIFO test
print("\n3. FIFO TEST")

print("First claim:", claim_queue.peek()["claimant"])

# 4. Approve first claim
print("\n4. APPROVE FIRST CLAIM")

result = process_claim(
    claim_queue,
    "Approved",
    found_items
)

print("Processed:", result)
print("Updated items:", found_items)

# 5. Reject second claim
print("\n5. REJECT SECOND CLAIM")

result = process_claim(
    claim_queue,
    "Rejected",
    found_items
)

print("Processed:", result)

# 6. Remaining queue
print("\n6. REMAINING CLAIMS")

for claim in claim_queue.display():
    print(claim)

print("Pending count:", claim_queue.count())

# 7. Empty queue test
print("\n7. EMPTY QUEUE TEST")

process_claim(claim_queue, "Approved", found_items)

print("Is queue empty:", claim_queue.is_empty())
print("Empty queue result:", claim_queue.dequeue())

print("\nF5 testing completed!")


# F6 - STACK UNDO TEST

from dsa.stack import UndoStack

print("\n--- F6 STACK UNDO TEST ---")

undo_stack = UndoStack()

# Sample deleted records
item1 = {
    "id": 501,
    "name": "College ID Card",
    "category": "ID Card",
    "location": "Library"
}

item2 = {
    "id": 502,
    "name": "Python Book",
    "category": "Book",
    "location": "Classroom"
}

item3 = {
    "id": 503,
    "name": "Water Bottle",
    "category": "Bottle",
    "location": "Canteen"
}

# 1. Push deleted records
print("\n1. PUSH DELETED RECORDS")

undo_stack.push(item1)
undo_stack.push(item2)
undo_stack.push(item3)

print("Deleted records:", undo_stack.count())

# 2. Display stack
print("\n2. STACK CONTENTS")

for item in undo_stack.display():
    print(item["name"])

# 3. Peek latest deletion
print("\n3. PEEK TEST")
print("Latest deleted:", undo_stack.peek()["name"])

# 4. Restore latest deletion
print("\n4. UNDO TEST")

restored1 = undo_stack.pop()
print("Restored:", restored1["name"])

restored2 = undo_stack.pop()
print("Restored:", restored2["name"])

# 5. Remaining records
print("\n5. REMAINING STACK")

for item in undo_stack.display():
    print(item["name"])

print("Remaining count:", undo_stack.count())

# 6. Empty stack test
print("\n6. EMPTY STACK TEST")

restored3 = undo_stack.pop()
print("Restored:", restored3["name"])

print("Is empty:", undo_stack.is_empty())
print("Empty pop result:", undo_stack.pop())

print("\nF6 testing completed!")
