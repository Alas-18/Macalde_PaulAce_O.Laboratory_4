class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = None
        self.right = None


class BinaryTree:
    """
    A general binary tree (not a BST) -- matches the slide's version:
    nodes are placed with insert_left/insert_right, not by comparing
    values, so searching and deleting have to walk the whole tree.
    """

    def __init__(self, root_value=None):
        self.root = Node(root_value) if root_value is not None else None

    # -- building the tree, the way the slide builds it ---------------------
    def insert_left(self, current_node, value):
        if current_node.left is None:
            current_node.left = Node(value)
        else:
            new_node = Node(value)
            new_node.left = current_node.left
            current_node.left = new_node

    def insert_right(self, current_node, value):
        if current_node.right is None:
            current_node.right = Node(value)
        else:
            new_node = Node(value)
            new_node.right = current_node.right
            current_node.right = new_node

    def insert(self, value):
        """Level-order insert: places the new value in the first open
        spot, so the web UI can grow the tree with a single "Insert"
        button instead of needing a target node."""
        if self.root is None:
            self.root = Node(value)
            return
        queue = [self.root]
        while queue:
            node = queue.pop(0)
            if node.left is None:
                node.left = Node(value)
                return
            queue.append(node.left)
            if node.right is None:
                node.right = Node(value)
                return
            queue.append(node.right)

    # -- traversals, string-built the way the slide does --------------------
    def inorder_traversal(self, start, traversal):
        if start:
            traversal = self.inorder_traversal(start.left, traversal)
            traversal += (str(start.value) + '-')
            traversal = self.inorder_traversal(start.right, traversal)
        return traversal

    def preorder_traversal(self, start, traversal):
        if start:
            traversal += (str(start.value) + " ")
            traversal = self.preorder_traversal(start.left, traversal)
            traversal = self.preorder_traversal(start.right, traversal)
        return traversal

    # -- the three methods the lab asks for ----------------------------------
    def search(self, root, key):
        """Since this isn't a BST, there's no left/right shortcut --
        we have to check every node."""
        if root is None:
            return False
        if root.value == key:
            return True
        return self.search(root.left, key) or self.search(root.right, key)

    def post_traversal(self, start, traversal):
        """Post-order traversal: left, right, then the node itself --
        built as a string, same style as the slide's inorder/preorder."""
        if start:
            traversal = self.post_traversal(start.left, traversal)
            traversal = self.post_traversal(start.right, traversal)
            traversal += (str(start.value) + " ")
        return traversal

    def delete_node(self, root, key):
        """General binary trees have no "natural" replacement for a
        deleted node with two children (no ordering to fall back on),
        so this uses the same technique as deleting from a heap:
        find the node to delete, find the deepest-rightmost node in
        the tree, copy that node's value into the deleted spot, then
        remove the now-duplicated deepest node from its original spot."""
        if root is None:
            return None
        if root.left is None and root.right is None:
            return None if root.value == key else root

        queue = [root]
        node_to_delete = None
        deepest = None
        while queue:
            deepest = queue.pop(0)
            if deepest.value == key:
                node_to_delete = deepest
            if deepest.left:
                queue.append(deepest.left)
            if deepest.right:
                queue.append(deepest.right)

        if node_to_delete:
            node_to_delete.value = deepest.value
            self._delete_deepest(root, deepest)

        return root

    def _delete_deepest(self, root, d_node):
        queue = [root]
        while queue:
            node = queue.pop(0)
            if node.right:
                if node.right is d_node:
                    node.right = None
                    return
                queue.append(node.right)
            if node.left:
                if node.left is d_node:
                    node.left = None
                    return
                queue.append(node.left)

    def delete(self, key):
        self.root = self.delete_node(self.root, key)

    # -- small helpers for the web UI (not required by the lab) -------------
    def contains(self, key):
        return self.search(self.root, key)

    def is_empty(self):
        return self.root is None

    def postorder_list(self):
        return self.post_traversal(self.root, "").split()

    def inorder_list(self):
        return [v for v in self.inorder_traversal(self.root, "").rstrip('-').split('-')]

    def preorder_list(self):
        return self.preorder_traversal(self.root, "").split()

    def levels(self):
        """Returns the tree level by level for display, e.g.
        [['R'], ['A', 'B'], ['C', 'D', 'E', 'F']] -- None marks a gap."""
        if self.root is None:
            return []
        levels = []
        current = [self.root]
        while any(n is not None for n in current):
            levels.append([n.value if n else None for n in current])
            nxt = []
            for n in current:
                nxt.append(n.left if n else None)
                nxt.append(n.right if n else None)
            current = nxt
        return levels