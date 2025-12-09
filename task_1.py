from anytree import NodeMixin, RenderTree


class BSTNode(NodeMixin):

    def __init__(self, key, parent=None):
        self.key = key
        self.left = None
        self.right = None
        self.parent = parent 


def insert(root, key):
    if root is None:
        return BSTNode(key)

    if key < root.key:
        if root.left is None:
            root.left = BSTNode(key, parent=root)
        else:
            insert(root.left, key)
    elif key > root.key:
        if root.right is None:
            root.right = BSTNode(key, parent=root)
        else:
            insert(root.right, key)

    return root


def find_max(root):
    if root is None:
        return None

    current = root
    while current.right is not None:
        current = current.right

    return current.key


def visualize_tree(root):
    if root is None:
        print("Tree is empty.")
        return

    for pre, fill, node in RenderTree(root):
        print(f"{pre}{node.key}")


if __name__ == "__main__":
    values = [10, 5, 3, 7, 20, 15, 30]
    tree_root = None

    for value in values:
        tree_root = insert(tree_root, value)

    print("=== Tree visualization ===")
    visualize_tree(tree_root)

    print("\nMaximum value in the tree:")
    print(find_max(tree_root))
