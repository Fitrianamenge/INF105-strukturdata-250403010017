
class BSTNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    # TUGAS 1: INSERT
    def insert(self, data):
        if self.root is None:
            self.root = BSTNode(data)
        else:
            self._insert_recursive(self.root, data)

    def _insert_recursive(self, node, data):
        if data < node.data:
            if node.left is None:
                node.left = BSTNode(data)
            else:
                self._insert_recursive(node.left, data)

        elif data > node.data:
            if node.right is None:
                node.right = BSTNode(data)
            else:
                self._insert_recursive(node.right, data)

    # TUGAS 1: SEARCH
    def search(self, data):
        return self._search_recursive(self.root, data)

    def _search_recursive(self, node, data):
        if node is None:
            return False

        if data == node.data:
            return True
        elif data < node.data:
            return self._search_recursive(node.left, data)
        else:
            return self._search_recursive(node.right, data)

    # TUGAS 1: IN-ORDER TRAVERSAL
    def inorder_traversal(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.data)
            self._inorder_recursive(node.right, result)

    # TUGAS 2: MENCARI NODE TERKECIL
    def find_min_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    # TUGAS 2: DELETE
    def delete(self, data):
        self.root = self._delete_recursive(self.root, data)

    def _delete_recursive(self, node, data):
        if node is None:
            return None

        if data < node.data:
            node.left = self._delete_recursive(node.left, data)

        elif data > node.data:
            node.right = self._delete_recursive(node.right, data)

        else:
            # Kasus 1: Node tidak memiliki anak
            if node.left is None and node.right is None:
                return None

            # Kasus 2: Node memiliki satu anak
            elif node.left is None:
                return node.right
            elif node.right is None:
                return node.left

            # Kasus 3: Node memiliki dua anak
            successor = self.find_min_node(node.right)
            node.data = successor.data
            node.right = self._delete_recursive(
                node.right, successor.data
            )

        return node

    # TUGAS 3: MENGHITUNG TINGGI POHON
    def get_height(self, node):
        if node is None:
            return -1

        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)

        return 1 + max(left_height, right_height)

    # TUGAS 3: MENGHITUNG BALANCE FACTOR
    def get_balance_factor(self, node):
        if node is None:
            return 0

        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)

        return left_height - right_height

    # TUGAS 3: ROTASI KIRI
    def rotate_left(self, z):
        if z is None or z.right is None:
            return z

        y = z.right
        T2 = y.left

        y.left = z
        z.right = T2

        return y

    # TUGAS 3: ROTASI KANAN
    def rotate_right(self, z):
        if z is None or z.left is None:
            return z

        y = z.left
        T3 = y.right

        y.right = z
        z.left = T3

        return y


# PROGRAM UTAMA
if __name__ == "__main__":

    # TUGAS 1: INSERT DAN SEARCH
    print("=== TUGAS 1: INSERT DAN SEARCH ===")

    bst = BinarySearchTree()

    data = [50, 30, 70, 20, 40, 60, 80]

    for value in data:
        bst.insert(value)

    print("Data In-Order:", bst.inorder_traversal())
    print("Pencarian 40:", bst.search(40))
    print("Pencarian 99:", bst.search(99))

    # TUGAS 2: DELETE
    print("\n=== TUGAS 2: DELETE ===")

    bst.delete(20)
    print("Setelah hapus 20:", bst.inorder_traversal())

    bst.delete(30)
    print("Setelah hapus 30:", bst.inorder_traversal())

    bst.delete(50)
    print("Setelah hapus 50:", bst.inorder_traversal())

    print("Root baru:", bst.root.data)

    # TUGAS 3: HEIGHT DAN BALANCE FACTOR
    print("\n=== TUGAS 3: HEIGHT DAN BALANCE FACTOR ===")

    # Pohon seimbang
    bst_balanced = BinarySearchTree()

    for value in [40, 20, 60, 10, 30, 50, 70]:
        bst_balanced.insert(value)

    print(
        "Tinggi pohon seimbang:",
        bst_balanced.get_height(bst_balanced.root)
    )
    print(
        "Balance Factor root:",
        bst_balanced.get_balance_factor(bst_balanced.root)
    )

    # Pohon miring ke kanan
    bst_skewed = BinarySearchTree()

    for value in [10, 20, 30, 40, 50, 60, 70]:
        bst_skewed.insert(value)

    print(
        "Tinggi pohon miring:",
        bst_skewed.get_height(bst_skewed.root)
    )
    print(
        "Balance Factor root:",
        bst_skewed.get_balance_factor(bst_skewed.root)
    )

    # ROTASI KIRI
    print("\n=== ROTASI KIRI ===")

    bst_rotation = BinarySearchTree()

    for value in [10, 20, 30]:
        bst_rotation.insert(value)

    bst_rotation.root = bst_rotation.rotate_left(bst_rotation.root)

    print("Hasil rotasi kiri:", bst_rotation.inorder_traversal())
    print("Root setelah rotasi kiri:", bst_rotation.root.data)

    # ROTASI KANAN
    print("\n=== ROTASI KANAN ===")

    bst_rotation2 = BinarySearchTree()

    for value in [30, 20, 10]:
        bst_rotation2.insert(value)

    bst_rotation2.root = bst_rotation2.rotate_right(
        bst_rotation2.root
    )

    print("Hasil rotasi kanan:", bst_rotation2.inorder_traversal())
    print("Root setelah rotasi kanan:", bst_rotation2.root.data)
