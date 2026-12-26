
# CAMPUSFIND - F2 LINEAR SEARCH

def linear_search(items, search_value, field="name"):

    results = []

    search_value = search_value.lower().strip()

    for item in items:

        value = str(item.get(field, "")).lower().strip()

        if search_value in value:
            results.append(item)

    return results


# Search by item ID
def linear_search_by_id(items, item_id):

    for item in items:

        if item["id"] == item_id:
            return item

    return None
