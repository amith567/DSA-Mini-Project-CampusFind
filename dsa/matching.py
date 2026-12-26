
# CAMPUSFIND - F4 POTENTIAL MATCHING
# Uses Hash Table for category indexing

from dsa.hash_table import HashTable


def normalize(value):
    return str(value).strip().casefold()


# Build category index
def build_category_index(found_items):

    category_table = HashTable(capacity=20)

    for item in found_items:

        if normalize(item.get("report_type", "")) != "found":
            continue

        category = normalize(item.get("category", ""))

        existing = category_table.search(category)

        if existing is None:
            category_table.insert(category, [item])
        else:
            existing.append(item)

    return category_table


# Find potential matches
def suggest_matches(lost_item, category_table):

    category = normalize(lost_item.get("category", ""))

    candidates = category_table.search(category)

    if not candidates:
        return []

    suggestions = []

    for found_item in candidates:

        reasons = []

        lost_name = normalize(lost_item.get("name", ""))
        found_name = normalize(found_item.get("name", ""))

        lost_location = normalize(lost_item.get("location", ""))
        found_location = normalize(found_item.get("location", ""))

        lost_date = normalize(lost_item.get("date", ""))
        found_date = normalize(found_item.get("date", ""))

        # Compare item names
        if lost_name and found_name:
            if lost_name in found_name or found_name in lost_name:
                reasons.append("Similar item name")

            else:
                lost_words = set(lost_name.split())
                found_words = set(found_name.split())

                if lost_words.intersection(found_words):
                    reasons.append("Common name keywords")

        # Compare locations
        if lost_location and lost_location == found_location:
            reasons.append("Same location")

        # Compare dates
        if lost_date and lost_date == found_date:
            reasons.append("Same date")

        # Suggest if at least one rule matches
        if reasons:

            suggestions.append({
                "item": found_item,
                "reasons": reasons,
                "score": len(reasons)
            })

    # Sort suggestions by number of matching reasons
    for i in range(len(suggestions)):
        for j in range(0, len(suggestions) - i - 1):

            if suggestions[j]["score"] < suggestions[j + 1]["score"]:
                suggestions[j], suggestions[j + 1] = (
                    suggestions[j + 1],
                    suggestions[j]
                )

    return suggestions
