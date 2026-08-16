class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None

    # Insert at end
    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
            return

        temp = self.head
        while temp.next != self.head:
            temp = temp.next

        temp.next = new_node
        new_node.next = self.head

    # Make last node point to an intermediate node (for testing)
    def disturb(self, position):
        temp = self.head
        target = None
        count = 1

        while temp.next != self.head:
            if count == position:
                target = temp
            temp = temp.next
            count += 1

        if target:
            temp.next = target

    # Correct the circular linked list
    def correct(self):
        visited = set()
        temp = self.head
        prev = None

        while temp not in visited:
            visited.add(temp)
            prev = temp
            temp = temp.next

        if temp != self.head:
            print("Incorrect link found at node:", temp.data)
            prev.next = self.head
            print("List corrected!")
        else:
            print("List is already correct.")

    # Display list
    def display(self):
        temp = self.head

        if temp is None:
            return

        while True:
            print(temp.data, end=" -> ")
            temp = temp.next

            if temp == self.head:
                break

        print("(Head)")


# Main Program
cll = CircularLinkedList()

n = int(input("Enter number of nodes: "))

for i in range(n):
    value = int(input(f"Enter node {i+1}: "))
    cll.insert(value)

pos = int(input("Enter position to disturb: "))
cll.disturb(pos)

cll.correct()

print("\nCircular Linked List:")
cll.display()