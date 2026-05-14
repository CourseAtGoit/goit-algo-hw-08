class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

# Function to insert a new node with the given key in the binary search tree    
def insert(root, key):
    if root is None:
        return Node(key)
    else:
        if key < root.val:
            root.left = insert(root.left, key)
        else:
            root.right = insert(root.right, key)
    return root

# Function to find the minimum value in a binary search tree
def find_min(node):
    if not node:
        return None
    while node.left:
        node = node.left
    return node.val

# Function to calculate the sum of all values in a binary tree
def sum_tree(node):
    if not node:
        return 0
    return node.val + sum_tree(node.left) + sum_tree(node.right)

# Function to delete a node with the given key from the binary search tree
def delete(root, key):
    if not root:
        return root

    if key < root.val:
        root.left = delete(root.left, key)
    elif key > root.val:
        root.right = delete(root.right, key)
    else:
        if not root.left:
            temp = root.right
            root = None
            return temp
        elif not root.right:
            temp = root.left
            root = None
            return temp
        min_node = find_min(root.right)
        if min_node:
            root.val = min_node
            root.right = delete(root.right, root.val)
    return root

if __name__ == "__main__":
    root = None
    keys = [20, 10, 30, 5, 15, 25, 35]
    for key in keys:
        root = insert(root, key)

    min_value = find_min(root)
    print(f"Minimum value in the tree: {min_value}")

    total_sum = sum_tree(root)
    print(f"Sum of all values in the tree: {total_sum}")

        
