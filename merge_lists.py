class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Insert node at the end
def insert(head, data):
    new_node = Node(data)

    if head is None:
        return new_node

    temp = head
    while temp.next:
        temp = temp.next

    temp.next = new_node
    return head


# Display linked list
def display(head):
    temp = head
    while temp:
        print(temp.data, end=" -> ")
        temp = temp.next
    print("None")


# Merge two sorted linked lists
def merge(head1, head2):
    dummy = Node(0)
    tail = dummy

    while head1 and head2:
        if head1.data <= head2.data:
            tail.next = head1
            head1 = head1.next
        else:
            tail.next = head2
            head2 = head2.next

        tail = tail.next

    # Add remaining nodes
    if head1:
        tail.next = head1
    else:
        tail.next = head2

    return dummy.next


# -------- Main Program --------

head1 = None
head2 = None

n1 = int(input("Enter number of elements in List 1: "))
print("Enter sorted elements:")
for _ in range(n1):
    head1 = insert(head1, int(input()))

n2 = int(input("Enter number of elements in List 2: "))
print("Enter sorted elements:")
for _ in range(n2):
    head2 = insert(head2, int(input()))

print("\nList 1:")
display(head1)

print("List 2:")
display(head2)

merged = merge(head1, head2)

print("Merged List:")
display(merged)