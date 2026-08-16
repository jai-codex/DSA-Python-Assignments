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


# Store postorder traversal
def postorder(root, result):
    if root:
        postorder(root.left, result)
        postorder(root.right, result)
        result.append(root.data)


# Find postorder predecessor
def postorder_predecessor(root, key):
    result = []
    postorder(root, result)

    if key not in result:
        return None

    index = result.index(key)

    if index == 0:
        return None

    return result[index - 1]


# -------- Main Program --------

root = None

n = int(input("Enter number of nodes: "))

print("Enter node values:")
for _ in range(n):
    root = insert(root, int(input()))

key = int(input("Enter node to find its postorder predecessor: "))

pred = postorder_predecessor(root, key)

print("\nPostorder Traversal:", end=" ")
temp = []
postorder(root, temp)
print(temp)

if pred is None:
    print("Postorder predecessor does not exist.")
else:
    print("Postorder predecessor of", key, "is", pred)