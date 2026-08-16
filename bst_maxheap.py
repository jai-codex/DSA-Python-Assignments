class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Insert into BST
def insert(root, data):
    if root is None:
        return Node(data)

    if data < root.data:
        root.left = insert(root.left, data)
    else:
        root.right = insert(root.right, data)

    return root


# Store inorder traversal (sorted values)
def inorder(root, arr):
    if root:
        inorder(root.left, arr)
        arr.append(root.data)
        inorder(root.right, arr)


# Convert BST to Max Heap
def convert_to_max_heap(root, arr):
    if root is None:
        return

    convert_to_max_heap(root.left, arr)
    convert_to_max_heap(root.right, arr)

    root.data = arr.pop()


# Preorder traversal to display Max Heap
def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)


# -------- Main Program --------

root = None

n = int(input("Enter number of nodes: "))

print("Enter node values:")
for _ in range(n):
    root = insert(root, int(input()))

values = []
inorder(root, values)

convert_to_max_heap(root, values)

print("\nPreorder Traversal of Max Heap:")
preorder(root)