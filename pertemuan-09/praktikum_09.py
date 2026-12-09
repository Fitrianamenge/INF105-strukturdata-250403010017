
from custom_queue import LinkedQueue


# Membuat kelas TreeNode
class TreeNode:
    """Representasi simpul tunggal pada Binary Tree."""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Membuat kelas BinaryTree
class BinaryTree:
    """Implementasi Binary Tree Kustom dari Nol."""

    def __init__(self, root_data=None):
        self.root = (
            TreeNode(root_data)
            if root_data is not None
            else None
        )

    # Menghitung tinggi pohon
    def get_height(self, node):
        """
        Menghitung tinggi pohon berdasarkan jumlah edge.
        Pohon kosong memiliki tinggi -1.
        Pohon dengan satu root memiliki tinggi 0.
        """

        if node is None:
            return -1

        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)

        return 1 + max(left_height, right_height)

    # Menghitung jumlah seluruh node
    def count_nodes(self, node):
        """Menghitung jumlah total simpul dalam pohon."""

        if node is None:
            return 0

        return (
            1
            + self.count_nodes(node.left)
            + self.count_nodes(node.right)
        )

    # Menghitung jumlah node daun
    def count_leaves(self, node):
        """Menghitung jumlah simpul daun."""

        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 1

        return (
            self.count_leaves(node.left)
            + self.count_leaves(node.right)
        )


# Program utama
if __name__ == "__main__":

    # Membuat Binary Tree dengan root A
    tree = BinaryTree('A')

    # Menambahkan anak kiri dan kanan A
    tree.root.left = TreeNode('B')
    tree.root.right = TreeNode('C')

    # Menambahkan anak kiri dan kanan B
    tree.root.left.left = TreeNode('D')
    tree.root.left.right = TreeNode('E')

    # Menambahkan anak kanan C
    tree.root.right.right = TreeNode('F')

    # Menampilkan struktur Binary Tree
    print("=== STRUKTUR BINARY TREE ===")
    print("          A")
    print("         / \\")
    print("        B   C")
    print("       / \\   \\")
    print("      D   E   F")

    # Menampilkan hasil perhitungan
    print("\n=== HASIL TUGAS 1 ===")

    print(
        "Tinggi Pohon :",
        tree.get_height(tree.root)
    )

    print(
        "Jumlah Node  :",
        tree.count_nodes(tree.root)
    )

    print(
        "Jumlah Daun  :",
        tree.count_leaves(tree.root)
    )
