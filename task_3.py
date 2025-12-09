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


def sum_values(root):
    if root is None:
        return 0
    return root.key + sum_values(root.left) + sum_values(root.right)


def visualize_tree(root):
    for pre, fill, node in RenderTree(root):
        print(f"{pre}{node.key}")


if __name__ == "__main__":
    values = [10, 4, 2, 6, 15, 12, 20]
    tree_root = None

    for value in values:
        tree_root = insert(tree_root, value)

    print("=== Tree visualization ===")
    visualize_tree(tree_root)

    print("\nSum of all values in the tree:")
    print(sum_values(tree_root))
