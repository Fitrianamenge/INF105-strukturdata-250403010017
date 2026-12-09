
import unittest

from praktikum_09 import (
    BinaryTree,
    TreeNode,
    build_tree_from_traversal,
    calculate_total_size
)


class TestBinaryTree(unittest.TestCase):

    def setUp(self):
        # Membuat Binary Tree untuk pengujian
        self.tree = BinaryTree('A')

        self.tree.root.left = TreeNode('B')
        self.tree.root.right = TreeNode('C')
        self.tree.root.left.left = TreeNode('D')
        self.tree.root.left.right = TreeNode('E')
        self.tree.root.right.right = TreeNode('F')

    # TUGAS 1: Menguji properti pohon
    def test_structural_properties(self):
        self.assertEqual(
            self.tree.get_height(self.tree.root), 2
        )

        self.assertEqual(
            self.tree.count_nodes(self.tree.root), 6
        )

        self.assertEqual(
            self.tree.count_leaves(self.tree.root), 3
        )

    # TUGAS 2: Menguji DFS
    def test_dfs_traversals(self):
        self.assertEqual(
            self.tree.preorder_traversal(self.tree.root),
            ['A', 'B', 'D', 'E', 'C', 'F']
        )

        self.assertEqual(
            self.tree.inorder_traversal(self.tree.root),
            ['D', 'B', 'E', 'A', 'C', 'F']
        )

        self.assertEqual(
            self.tree.postorder_traversal(self.tree.root),
            ['D', 'E', 'B', 'F', 'C', 'A']
        )

    # TUGAS 3: Menguji BFS
    def test_bfs_traversal(self):
        self.assertEqual(
            self.tree.level_order_traversal(),
            ['A', 'B', 'C', 'D', 'E', 'F']
        )

    # TUGAS 3: Menguji rekonstruksi pohon
    def test_tree_reconstruction(self):
        reconstructed_root = build_tree_from_traversal(
            ['A', 'B', 'D', 'E', 'C', 'F'],
            ['D', 'B', 'E', 'A', 'C', 'F']
        )

        temp_tree = BinaryTree()
        temp_tree.root = reconstructed_root

        self.assertEqual(
            temp_tree.postorder_traversal(temp_tree.root),
            ['D', 'E', 'B', 'F', 'C', 'A']
        )

    # TUGAS 2: Menguji ukuran direktori
    def test_calculate_total_size(self):
        root = TreeNode(0)
        dokumen = TreeNode(0)
        media = TreeNode(0)

        root.left = dokumen
        root.right = media

        dokumen.left = TreeNode(2400)
        dokumen.right = TreeNode(600)
        media.left = TreeNode(15000)

        self.assertEqual(calculate_total_size(root), 18000)


if __name__ == '__main__':
    unittest.main()
