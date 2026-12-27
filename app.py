
from flask import Flask, render_template, request, redirect, url_for, abort
import time

from database.db import (
    init_db, add_item, get_all_items, update_item,
    delete_item, update_item_status, restore_item
)

from dsa.linked_list import LinkedList
from dsa.searching import linear_search
from dsa.hash_table import HashTable
from dsa.sorting import bubble_sort, insertion_sort
from dsa.matching import build_category_index, suggest_matches
from dsa.queue import ClaimQueue, process_claim
from dsa.stack import UndoStack


app = Flask(__name__)
init_db()

items_list = LinkedList()
claim_queue = ClaimQueue()
undo_stack = UndoStack()


# LOAD DATABASE RECORDS
def load_items():
    global items_list
    items_list = LinkedList()

    for item in reversed(get_all_items()):
        items_list.insert(item)


load_items()


# F2: HASH TABLE
def build_item_hash_table():
    table = HashTable()

    for item in items_list.display():
        table.insert(item["id"], item)

    return table


# F3: SORTING
def get_sorted_items():
    items = items_list.display()

    algorithm = request.args.get("algorithm", "bubble")
    order = request.args.get("order", "ascending")
    key = request.args.get("key", "date")

    reverse = order == "descending"

    if algorithm == "insertion":
        sorted_items = insertion_sort(items, key, reverse)
    else:
        sorted_items = bubble_sort(items, key, reverse)

    return sorted_items, algorithm, order, key


# HOME
@app.route("/")
def home():
    items = sorted(
        items_list.display(),
        key=lambda x: x["id"],
        reverse=True
    )

    return render_template(
        "index.html",
        items=items,
        undo_available=not undo_stack.is_empty()
    )


# REPORT ITEM
@app.route("/report", methods=["GET", "POST"])
def report():
    if request.method == "POST":
        item = {
            "name": request.form.get("name", "").strip(),
            "category": request.form.get("category", "").strip(),
            "description": request.form.get("description", "").strip(),
            "location": request.form.get("location", "").strip(),
            "date": request.form.get("date", "").strip(),
            "report_type": request.form.get("report_type", "").strip(),
            "status": "Pending"
        }

        required = ["name", "category", "location", "date", "report_type"]

        if any(not item[field] for field in required):
            return "Please fill in all required fields.", 400

        if item["report_type"] not in ["Lost", "Found"]:
            return "Invalid report type.", 400

        item["id"] = add_item(item)
        items_list.insert(item)

        return redirect(url_for("home"))

    return render_template("report.html")


# EDIT ITEM
@app.route("/edit/<int:item_id>", methods=["GET", "POST"])
def edit(item_id):
    item = items_list.search(item_id)

    if item is None:
        abort(404)

    if request.method == "POST":
        updated_data = {
            "name": request.form.get("name", "").strip(),
            "category": request.form.get("category", "").strip(),
            "description": request.form.get("description", "").strip(),
            "location": request.form.get("location", "").strip(),
            "date": request.form.get("date", "").strip(),
            "report_type": request.form.get("report_type", "").strip()
        }

        required = ["name", "category", "location", "date", "report_type"]

        if any(not updated_data[field] for field in required):
            return "Please fill in all required fields.", 400

        if updated_data["report_type"] not in ["Lost", "Found"]:
            return "Invalid report type.", 400

        items_list.update(item_id, updated_data)
        update_item(item_id, updated_data)

        return redirect(url_for("home"))

    return render_template("edit.html", item=item)


# F6: DELETE ITEM AND PUSH INTO STACK
@app.route("/delete/<int:item_id>", methods=["POST"])
def delete(item_id):
    item = items_list.search(item_id)

    if item is None:
        abort(404)

    deleted_item = item.copy()

    # Save deleted item in Stack
    undo_stack.push(deleted_item)

    # Delete from Linked List and Database
    items_list.delete(item_id)
    delete_item(item_id)

    return redirect(url_for("home"))


# F6: UNDO DELETE AND RESTORE ITEM
@app.route("/undo-delete", methods=["POST"])
def undo_delete():
    if undo_stack.is_empty():
        return redirect(url_for("home"))

    item = undo_stack.pop()

    try:
        restore_item(item)
        items_list.insert(item)
    except Exception:
        undo_stack.push(item)
        raise

    return redirect(url_for("home"))


# F2: SEARCH
@app.route("/search")
def search():
    query = request.args.get("q", "").strip()
    field = request.args.get("field", "name")

    results = []
    searched = bool(query)

    if searched:
        if field == "id":
            try:
                table = build_item_hash_table()
                found = table.search(int(query))

                if found is not None:
                    results = [found]
            except ValueError:
                results = []

        elif field in ["name", "category"]:
            results = linear_search(items_list.display(), query, field)

    return render_template(
        "search.html",
        results=results,
        query=query,
        searched=searched
    )


# F3: SORT
@app.route("/sort")
def sort():
    sorted_items, algorithm, order, key = get_sorted_items()

    return render_template(
        "sort.html",
        items=sorted_items,
        algorithm=algorithm,
        order=order,
        key=key
    )


# F4: LOST AND FOUND MATCHING
@app.route("/matches/<int:item_id>")
def matches(item_id):
    lost_item = items_list.search(item_id)

    if lost_item is None:
        abort(404)

    if lost_item["report_type"].casefold() != "lost":
        return "Matching is available for Lost items only.", 400

    category_table = build_category_index(items_list.display())
    suggestions = suggest_matches(lost_item, category_table)

    return render_template(
        "matches.html",
        lost_item=lost_item,
        suggestions=suggestions
    )


# F5: SUBMIT CLAIM
@app.route("/claim/<int:item_id>", methods=["GET", "POST"])
def claim(item_id):
    item = items_list.search(item_id)

    if item is None:
        abort(404)

    if item["report_type"].casefold() != "found":
        return "Claims are available for Found items only.", 400

    if item["status"] != "Pending":
        return "This item is no longer available for claims.", 400

    if request.method == "POST":
        claimant_name = request.form.get("claimant_name", "").strip()
        student_id = request.form.get("student_id", "").strip()
        contact = request.form.get("contact", "").strip()
        reason = request.form.get("reason", "").strip()

        if not all([claimant_name, student_id, contact, reason]):
            return "Please fill in all claim details.", 400

        new_claim = {
            "item_id": item_id,
            "item_name": item["name"],
            "claimant_name": claimant_name,
            "student_id": student_id,
            "contact": contact,
            "reason": reason,
            "status": "Pending"
        }

        claim_queue.enqueue(new_claim)
        return redirect(url_for("view_claims"))

    return render_template("claim_form.html", item=item)


# F5: VIEW CLAIMS
@app.route("/claims")
def view_claims():
    return render_template(
        "claims.html",
        claims=claim_queue.display()
    )


# F5: PROCESS CLAIM FIFO
@app.route("/process-claim", methods=["POST"])
def process_claim_route():
    decision = request.form.get("decision", "")

    claim = process_claim(
        claim_queue,
        decision,
        items_list.display()
    )

    if isinstance(claim, dict) and decision == "Approved":
        update_item_status(claim["item_id"], "Returned")

    return redirect(url_for("view_claims"))



# F7: PERFORMANCE ANALYSIS
@app.route("/performance")
def performance():
    # Use repeatable sample records so results can be compared fairly.
    sizes = [50, 100, 200, 400]
    results = []

    for size in sizes:
        sample = [
            {"name": f"Item {size - index:05d}", "date": "2026-12-01"}
            for index in range(size)
        ]

        timings = {"bubble": [], "insertion": []}
        for _ in range(3):
            start = time.perf_counter()
            bubble_sort(sample, key="name")
            timings["bubble"].append((time.perf_counter() - start) * 1000)

            start = time.perf_counter()
            insertion_sort(sample, key="name")
            timings["insertion"].append((time.perf_counter() - start) * 1000)

        # Median reduces the effect of short-lived system activity.
        bubble_ms = sorted(timings["bubble"])[1]
        insertion_ms = sorted(timings["insertion"])[1]
        results.append({
            "size": size,
            "bubble_ms": round(bubble_ms, 4),
            "insertion_ms": round(insertion_ms, 4)
        })

    return render_template(
        "performance.html",
        results=results,
        item_count=len(items_list.display())
    )


if __name__ == "__main__":
    app.run(debug=True)
