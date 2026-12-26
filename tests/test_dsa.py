
import sys
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from dsa.linked_list import LinkedList
from dsa.searching import linear_search
from dsa.sorting import bubble_sort, insertion_sort
from dsa.queue import ClaimQueue
from dsa.stack import UndoStack


# ==========================================
# F1 - LINKED LIST TESTS
# ==========================================

def test_linked_list():
    linked = LinkedList()

    item1 = {"id": 1, "name": "Water Bottle"}
    item2 = {"id": 2, "name": "College Bag"}

    assert linked.insert(item1) is True
    assert linked.insert(item2) is True
    assert linked.count() == 2

    assert linked.search(1) == item1
    assert linked.search(99) is None

    assert linked.update(1, {"name": "Blue Water Bottle"}) is True
    assert linked.search(1)["name"] == "Blue Water Bottle"

    assert linked.delete(2) == item2
    assert linked.count() == 1

    assert linked.delete(99) is None

    print("PASS: F1 Linked List")


def test_duplicate_id():
    linked = LinkedList()

    item = {"id": 1, "name": "College ID Card"}

    assert linked.insert(item) is True
    assert linked.insert(item) is False

    print("PASS: F1 Duplicate ID")


# ==========================================
# F2 - SEARCHING TESTS
# ==========================================

def test_linear_search():
    items = [
        {"id": 1, "name": "Water Bottle"},
        {"id": 2, "name": "College Bag"},
        {"id": 3, "name": "Python Book"}
    ]

    result = linear_search(items, "Bottle")
    assert len(result) == 1

    missing = linear_search(items, "Unknown Item")
    assert len(missing) == 0

    print("PASS: F2 Linear Search")


# ==========================================
# F3 - SORTING TESTS
# ==========================================

def test_sorting():
    items = [
        {"name": "Zebra"},
        {"name": "Apple"},
        {"name": "Mango"}
    ]

    bubble_result = bubble_sort(items, "name")
    insertion_result = insertion_sort(items, "name")

    expected = ["Apple", "Mango", "Zebra"]

    assert [x["name"] for x in bubble_result] == expected
    assert [x["name"] for x in insertion_result] == expected

    # Confirm original list was not modified
    assert items[0]["name"] == "Zebra"

    print("PASS: F3 Bubble Sort and Insertion Sort")


# ==========================================
# F5 - QUEUE TESTS
# ==========================================

def test_empty_queue():
    queue = ClaimQueue()

    assert queue.is_empty() is True
    assert queue.dequeue() is None
    assert queue.peek() is None

    print("PASS: F5 Empty Queue")


def test_queue_fifo():
    queue = ClaimQueue()

    queue.enqueue({"claimant": "Student A"})
    queue.enqueue({"claimant": "Student B"})
    queue.enqueue({"claimant": "Student C"})

    assert queue.count() == 3
    assert queue.peek()["claimant"] == "Student A"

    assert queue.dequeue()["claimant"] == "Student A"
    assert queue.dequeue()["claimant"] == "Student B"
    assert queue.dequeue()["claimant"] == "Student C"

    assert queue.is_empty() is True

    print("PASS: F5 FIFO Queue")


# ==========================================
# F6 - STACK TESTS
# ==========================================

def test_empty_stack():
    stack = UndoStack()

    assert stack.is_empty() is True
    assert stack.pop() is None
    assert stack.peek() is None

    print("PASS: F6 Empty Stack")


def test_stack_lifo():
    stack = UndoStack()

    stack.push({"name": "First Item"})
    stack.push({"name": "Second Item"})
    stack.push({"name": "Third Item"})

    assert stack.count() == 3
    assert stack.peek()["name"] == "Third Item"

    assert stack.pop()["name"] == "Third Item"
    assert stack.pop()["name"] == "Second Item"
    assert stack.pop()["name"] == "First Item"

    assert stack.is_empty() is True

    print("PASS: F6 LIFO Stack")


# ==========================================
# RUN ALL TESTS
# ==========================================

if __name__ == "__main__":

    print("=" * 50)
    print("CAMPUSFIND - AUTOMATED DSA TESTING")
    print("=" * 50)

    tests = [
        test_linked_list,
        test_duplicate_id,
        test_linear_search,
        test_sorting,
        test_empty_queue,
        test_queue_fifo,
        test_empty_stack,
        test_stack_lifo
    ]

    passed = 0

    for test in tests:
        try:
            test()
            passed += 1
        except Exception as error:
            print(f"FAIL: {test.__name__}")
            print(f"Reason: {error}")

    print("\n" + "=" * 50)
    print(f"RESULT: {passed}/{len(tests)} TESTS PASSED")
    print("=" * 50)

    if passed == len(tests):
        print("ALL AUTOMATED TESTS PASSED!")
    else:
        print("SOME TESTS FAILED. CHECK THE ERRORS ABOVE.")
