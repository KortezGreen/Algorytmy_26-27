class BinaryNode:
    # ZADANIE 1 – Węzeł drzewa binarnego

    def __init__(self, value):
        self.value = value
        self.left_child = None
        self.right_child = None

    def is_leaf(self):
        return self.left_child is None and self.right_child is None

    def traverse_pre_order(self, visit):
        visit(self.value)
        if self.left_child is not None:
            self.left_child.traverse_pre_order(visit)
        if self.right_child is not None:
            self.right_child.traverse_pre_order(visit)

    def traverse_in_order(self, visit):
        if self.left_child is not None:
            self.left_child.traverse_in_order(visit)
        visit(self.value)
        if self.right_child is not None:
            self.right_child.traverse_in_order(visit)

    def traverse_post_order(self, visit):
        if self.left_child is not None:
            self.left_child.traverse_post_order(visit)
        if self.right_child is not None:
            self.right_child.traverse_post_order(visit)
        visit(self.value)


class BinarySearchTree:
    # ZADANIE 2 – Budowa, wyszukiwanie i wyświetlanie BST

    def __init__(self):
        self.root = None

    def insert(self, value):
        self.root = self._insert(self.root, value)

    def _insert(self, node, value):
        if node is None:
            return BinaryNode(value)

        if value < node.value:
            node.left_child = self._insert(node.left_child, value)
        elif value > node.value:
            node.right_child = self._insert(node.right_child, value)

        return node

    def contains(self, value):
        current = self.root
        while current is not None:
            if value == current.value:
                return True
            elif value < current.value:
                current = current.left_child
            else:
                current = current.right_child
        return False

    def show(self):
        if self.root is None:
            print("Puste drzewo")
        else:
            self._show(self.root, "", "Korzeń")

    def _show(self, node, indent, label):
        if node is not None:
            print(f"{indent}{label}: {node.value}")
            self._show(node.left_child, indent + "    ", "L")
            self._show(node.right_child, indent + "    ", "P")

    # ZADANIE 4 – Usuwanie węzła z BST

    def remove(self, value):
        self.root = self._remove(self.root, value)

    def _remove(self, node, value):
        if node is None:
            return None

        if value < node.value:
            node.left_child = self._remove(node.left_child, value)
        elif value > node.value:
            node.right_child = self._remove(node.right_child, value)
        else:

            if node.is_leaf():
                return None

            if node.left_child is None:
                return node.right_child
            if node.right_child is None:
                return node.left_child

            min_node = node.right_child
            while min_node.left_child is not None:
                min_node = min_node.left_child

            node.value = min_node.value
            node.right_child = self._remove(node.right_child, min_node.value)

        return node


def main():
    etap = 4

    print("1. Czy węzeł jest liściem?")
    node = BinaryNode(30)
    print("Bez dzieci:", node.is_leaf())
    node.left_child = BinaryNode(20)
    print("Z lewym dzieckiem:", node.is_leaf())

    node = BinaryNode(30)
    node.right_child = BinaryNode(40)
    print("Z prawym dzieckiem:", node.is_leaf())

    if etap < 2:
        return

    print("\n2. Budowa i wyszukiwanie")
    tree = BinarySearchTree()
    tree.show()

    values = [50, 30, 70, 20, 40, 60]
    for value in values:
        tree.insert(value)

    tree.insert(30)
    tree.show()

    print("contains(40):", tree.contains(40))
    print("contains(45):", tree.contains(45))

    if etap < 3:
        return

    print("\n3. Przejścia drzewa")
    print("Preorder:")
    tree.root.traverse_pre_order(print)

    print("Inorder:")
    tree.root.traverse_in_order(print)

    print("Postorder:")
    tree.root.traverse_post_order(print)

    if etap < 4:
        return

    print("\n4. Usuwanie")
    for removed in values:
        tree = BinarySearchTree()
        for value in values:
            tree.insert(value)

        print(f"Po remove({removed}):")
        tree.remove(removed)
        tree.show()



if __name__ == "__main__":
    main()
