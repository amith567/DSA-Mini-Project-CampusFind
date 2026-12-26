
# CAMPUSFIND - F5 CLAIM QUEUE
# FIFO: First In, First Out

class QueueNode:

    def __init__(self, claim):
        self.claim = claim
        self.next = None


class ClaimQueue:

    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    # Add a new claim
    def enqueue(self, claim):

        new_node = QueueNode(claim)

        if self.rear is None:
            self.front = new_node
            self.rear = new_node

        else:
            self.rear.next = new_node
            self.rear = new_node

        self.size += 1

    # Process the oldest claim
    def dequeue(self):

        if self.front is None:
            return None

        claim = self.front.claim
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        self.size -= 1

        return claim

    # View the first claim
    def peek(self):

        if self.front is None:
            return None

        return self.front.claim

    # Check empty queue
    def is_empty(self):
        return self.front is None

    # Count pending claims
    def count(self):
        return self.size

    # Display all claims
    def display(self):

        current = self.front
        claims = []

        while current is not None:
            claims.append(current.claim)
            current = current.next

        return claims


# Process a claim after reviewer verification
def process_claim(queue, decision, items):

    if queue.is_empty():
        return "No pending claims"

    if decision not in ("Approved", "Rejected"):
        return "Invalid decision"

    claim = queue.dequeue()

    claim["status"] = decision

    if decision == "Approved":

        for item in items:

            if str(item["id"]) == str(claim["item_id"]):

                item["status"] = "Returned"
                break

    return claim
