class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Insert into BST
def insert(root, data):
    if root is None:
        return Node(data)

    current = root

    while True:
        if data < current.data:
            if current.left is None:
                current.left = Node(data)
                break
            current = current.left
        else:
            if current.right is None:
                current.right = Node(data)
                break
            current = current.right

    return root


# Find LCA without recursion
def find_lca(root, n1, n2):
    current = root

    while current:
        if n1 < current.data and n2 < current.data:
            current = current.left
        elif n1 > current.data and n2 > current.data:
            current = current.right
        else:
            return current

    return None


# -------- Main Program --------

root = None

n = int(input("Enter number of nodes: "))

print("Enter node values:")
for _ in range(n):
    value = int(input())
    root = insert(root, value)

n1 = int(input("Enter first node: "))
n2 = int(input("Enter second node: "))

lca = find_lca(root, n1, n2)

if lca:
    print("Lowest Common Ancestor is:", lca.data)
else:
    print("LCA not found.")