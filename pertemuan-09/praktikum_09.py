
from custom_queue import LinkedQueue


# ==========================================
# KELAS TREENODE
# ==========================================
class TreeNode:
    """Representasi simpul pada Binary Tree."""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# ==========================================
# KELAS BINARYTREE
# ==========================================
class BinaryTree:
    """Implementasi Binary Tree Kustom."""

    def __init__(self, root_data=None):
        self.root = (
            TreeNode(root_data)
            if root_data is not None
            else None
        )

    # TUGAS 1: Menghitung tinggi pohon
    def get_height(self, node):
        if node is None:
            return -1

        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)

        return 1 + max(left_height, right_height)

    # TUGAS 1: Menghitung jumlah node
    def count_nodes(self, node):
        if node is None:
            return 0

        return (
            1
            + self.count_nodes(node.left)
            + self.count_nodes(node.right)
        )

    # TUGAS 1: Menghitung jumlah daun
    def count_leaves(self, node):
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 1

        return (
            self.count_leaves(node.left)
            + self.count_leaves(node.right)
        )

    # TUGAS 2: Pre-Order (NLR)
    def preorder_traversal(self, node, result=None):
        if result is None:
            result = []

        if node is not None:
            result.append(node.data)
            self.preorder_traversal(node.left, result)
            self.preorder_traversal(node.right, result)

        return result

    # TUGAS 2: In-Order (LNR)
    def inorder_traversal(self, node, result=None):
        if result is None:
            result = []

        if node is not None:
            self.inorder_traversal(node.left, result)
            result.append(node.data)
            self.inorder_traversal(node.right, result)

        return result

    # TUGAS 2: Post-Order (LRN)
    def postorder_traversal(self, node, result=None):
        if result is None:
            result = []

        if node is not None:
            self.postorder_traversal(node.left, result)
            self.postorder_traversal(node.right, result)
            result.append(node.data)

        return result

    # TUGAS 3: BFS / Level-Order
    def level_order_traversal(self):
        """Penelusuran BFS menggunakan LinkedQueue."""

        if self.root is None:
            return []

        result = []
        queue = LinkedQueue()

        queue.enqueue(self.root)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)

            if current.left is not None:
                queue.enqueue(current.left)

            if current.right is not None:
                queue.enqueue(current.right)

        return result


# ==========================================
# TUGAS 2: MENGHITUNG UKURAN DIREKTORI
# ==========================================
def calculate_total_size(node):
    if node is None:
        return 0

    left_size = calculate_total_size(node.left)
    right_size = calculate_total_size(node.right)

    return node.data + left_size + right_size


# ==========================================
# TUGAS 3: REKONSTRUKSI BINARY TREE
# ==========================================
def build_tree_from_traversal(preorder_list, inorder_list):
    """Merekonstruksi Binary Tree dari Pre-Order dan In-Order."""

    if not preorder_list or not inorder_list:
        return None

    # Elemen pertama Pre-Order adalah Root
    root_val = preorder_list[0]
    root = TreeNode(root_val)

    # Mencari posisi Root pada In-Order
    mid_idx = inorder_list.index(root_val)

    # Membuat subtree kiri
    root.left = build_tree_from_traversal(
        preorder_list[1:mid_idx + 1],
        inorder_list[:mid_idx]
    )

    # Membuat subtree kanan
    root.right = build_tree_from_traversal(
        preorder_list[mid_idx + 1:],
        inorder_list[mid_idx + 1:]
    )

    return root


# ==========================================
# PROGRAM UTAMA
# ==========================================
if __name__ == "__main__":

    # MEMBUAT BINARY TREE TUGAS 1
    tree = BinaryTree('A')

    tree.root.left = TreeNode('B')
    tree.root.right = TreeNode('C')
    tree.root.left.left = TreeNode('D')
    tree.root.left.right = TreeNode('E')
    tree.root.right.right = TreeNode('F')

    # MENAMPILKAN STRUKTUR POHON
    print("=== STRUKTUR BINARY TREE ===")
    print("          A")
    print("         / \\")
    print("        B   C")
    print("       / \\   \\")
    print("      D   E   F")

    # ======================================
    # HASIL TUGAS 1
    # ======================================
    print("\n=== HASIL TUGAS 1 ===")

    print("Tinggi Pohon :", tree.get_height(tree.root))
    print("Jumlah Node  :", tree.count_nodes(tree.root))
    print("Jumlah Daun  :", tree.count_leaves(tree.root))

    # ======================================
    # HASIL TUGAS 2: DFS
    # ======================================
    print("\n=== HASIL TUGAS 2: DFS ===")

    print(
        "Pre-Order :",
        tree.preorder_traversal(tree.root)
    )

    print(
        "In-Order  :",
        tree.inorder_traversal(tree.root)
    )

    print(
        "Post-Order:",
        tree.postorder_traversal(tree.root)
    )

    # ======================================
    # TUGAS 2: KALKULASI UKURAN DIREKTORI
    # ======================================
    root = TreeNode(0)
    dokumen = TreeNode(0)
    media = TreeNode(0)

    root.left = dokumen
    root.right = media

    dokumen.left = TreeNode(2400)   # Skripsi.pdf
    dokumen.right = TreeNode(600)   # Laporan.docx

    media.left = TreeNode(15000)    # Video_Demo.mp4

    print("\n=== KALKULASI UKURAN DIREKTORI ===")

    print(
        "Total ukuran direktori Root:",
        calculate_total_size(root),
        "KB"
    )

    # ======================================
    # TUGAS 3: BFS / LEVEL-ORDER
    # ======================================
    print("\n=== HASIL TUGAS 3: BFS / LEVEL-ORDER ===")

    print(
        "Level-Order:",
        tree.level_order_traversal()
    )

    # ======================================
    # TUGAS 3: REKONSTRUKSI BINARY TREE
    # ======================================
    print("\n=== REKONSTRUKSI BINARY TREE ===")

    pre_seq = ['A', 'B', 'D', 'E', 'C', 'F']
    in_seq = ['D', 'B', 'E', 'A', 'C', 'F']

    reconstructed_tree = BinaryTree()

    reconstructed_tree.root = build_tree_from_traversal(
        pre_seq,
        in_seq
    )

    print("Pre-Order :", pre_seq)
    print("In-Order  :", in_seq)

    print(
        "Post-Order:",
        reconstructed_tree.postorder_traversal(
            reconstructed_tree.root
        )
    )
