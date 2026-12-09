
import unittest

from praktikum_09 import (
    BinaryTree,
    TreeNode,
    level_order,
    reconstruct_tree,
)


class TestBinaryTree(unittest.TestCase):

    def setUp(self):
        self.tree = BinaryTree("A")
        self.tree.root.left = TreeNode("B")
        self.tree.root.right = TreeNode("C")
        self.tree.root.left.left = TreeNode("D")
        self.tree.root.left.right = TreeNode("E")
        self.tree.root.right.right = TreeNode("F")

    def test_get_height(self):
        self.assertEqual(self.tree.get_height(self.tree.root), 2)

    def test_count_nodes(self):
        self.assertEqual(self.tree.count_nodes(self.tree.root), 6)

    def test_count_leaves(self):
        self.assertEqual(self.tree.count_leaves(self.tree.root), 3)

    def test_preorder(self):
        self.assertEqual(
            self.tree.preorder(self.tree.root),
            ["A", "B", "D", "E", "C", "F"]
        )

    def test_inorder(self):
        self.assertEqual(
            self.tree.inorder(self.tree.root),
            ["D", "B", "E", "A", "C", "F"]
        )

    def test_postorder(self):
        self.assertEqual(
            self.tree.postorder(self.tree.root),
            ["D", "E", "B", "F", "C", "A"]
        )

    def test_level_order(self):
        self.assertEqual(
            level_order(self.tree.root),
            ["A", "B", "C", "D", "E", "F"]
        )

    def test_reconstruct_tree(self):
        preorder = ["A", "B", "D", "E", "C", "F"]
        inorder = ["D", "B", "E", "A", "C", "F"]

        root = reconstruct_tree(preorder, inorder)

        self.assertEqual(
            self.tree.postorder(root),
            ["D", "E", "B", "F", "C", "A"]
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
