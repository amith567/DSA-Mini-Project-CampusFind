
import sys
from pathlib import Path

# Make the project root accessible
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from database.db import (
    init_db,
    add_item,
    get_all_items,
    delete_item
)

def run_test():
    print("=" * 50)
    print("CAMPUSFIND - 50 SYNTHETIC RECORD TEST")
    print("=" * 50)

    init_db()

    created_ids = []

    try:
        # Create 50 synthetic records
        for i in range(1, 51):
            item = {
                "name": "Water Bottle" if i in (5, 15) else f"Test Item {i}",
                "category": "Bottle" if i in (5, 15) else "Testing",
                "description": f"Synthetic test record {i}",
                "location": "College Campus",
                "date": f"2026-12-{(i % 28) + 1:02d}",
                "report_type": "Lost" if i % 2 == 0 else "Found",
                "status": "Pending"
            }

            item_id = add_item(item)
            created_ids.append(item_id)

        print(f"\nRecords created: {len(created_ids)}")

        # Verify records
        all_items = get_all_items()
        test_items = [
            item for item in all_items
            if item["id"] in created_ids
        ]

        print(f"Records verified: {len(test_items)}")

        # Duplicate name test
        duplicate_count = sum(
            1 for item in test_items
            if item["name"] == "Water Bottle"
        )
        print(f"Duplicate name records: {duplicate_count}")

        # Successful search test
        found = [
            item for item in test_items
            if item["name"] == "Water Bottle"
        ]
        print(f"Duplicate-name search results: {len(found)}")

        # Unsuccessful search test
        missing = [
            item for item in test_items
            if "Nonexistent Item XYZ" in item["name"]
        ]
        print(f"Unsuccessful search results: {len(missing)}")

        # Lost and Found count
        lost_count = sum(
            1 for item in test_items
            if item["report_type"] == "Lost"
        )
        found_count = sum(
            1 for item in test_items
            if item["report_type"] == "Found"
        )

        print(f"Lost records: {lost_count}")
        print(f"Found records: {found_count}")

        print("\n50-RECORD TEST COMPLETED!")

    finally:
        # Remove only records created by this test
        for item_id in created_ids:
            delete_item(item_id)

        print("Synthetic test records cleaned up.")
        print("=" * 50)


if __name__ == "__main__":
    run_test()
