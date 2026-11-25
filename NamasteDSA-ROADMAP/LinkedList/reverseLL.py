def reverseLL(head):
    prev = None #this will be the new head of the reversed linked list
    current = head # this will be used to traverse the original linked list

    while current:
        next_node = current.next  # Store the next node
        current.next = prev       # Reverse the link
        prev = current            # Move prev to current
        current = next_node       # Move to the next node

    return prev  # New head of the reversed linked list