
import unittest
from praktikum_10 import BinarySearchTree


class TestBinarySearchTree(unittest.TestCase):

    def setUp(self):
        self.bst = BinarySearchTree()

        for value in [50, 30, 70, 20, 40, 60, 80]:
            self.bst.insert(value)

    # Menguji INSERT
    def test_insert(self):
        self.assertEqual(
            self.bst.inorder_traversal(),
            [20, 30, 40, 50, 60, 70, 80]
        )

    # Menguji SEARCH
    def test_search(self):
        self.assertTrue(self.bst.search(40))
        self.assertFalse(self.bst.search(99))

    # Menguji IN-ORDER TRAVERSAL
    def test_inorder_traversal(self):
        self.assertEqual(
            self.bst.inorder_traversal(),
            [20, 30, 40, 50, 60, 70, 80]
        )

    # Menguji DELETE
    def test_delete(self):
        self.bst.delete(20)
        self.assertEqual(
            self.bst.inorder_traversal(),
            [30, 40, 50, 60, 70, 80]
        )

        self.bst.delete(30)
        self.assertEqual(
            self.bst.inorder_traversal(),
            [40, 50, 60, 70, 80]
        )

        self.bst.delete(50)
        self.assertEqual(
            self.bst.inorder_traversal(),
            [40, 60, 70, 80]
        )

    # Menguji HEIGHT
    def test_get_height(self):
        self.assertEqual(
            self.bst.get_height(self.bst.root), 2
        )

    # Menguji BALANCE FACTOR
    def test_balance_factor(self):
        self.assertEqual(
            self.bst.get_balance_factor(self.bst.root), 0
        )

    # Menguji ROTASI KIRI
    def test_rotate_left(self):
        bst = BinarySearchTree()

        for value in [10, 20, 30]:
            bst.insert(value)

        bst.root = bst.rotate_left(bst.root)

        self.assertEqual(bst.root.data, 20)
        self.assertEqual(
            bst.inorder_traversal(), [10, 20, 30]
        )

    # Menguji ROTASI KANAN
    def test_rotate_right(self):
        bst = BinarySearchTree()

        for value in [30, 20, 10]:
            bst.insert(value)

        bst.root = bst.rotate_right(bst.root)

        self.assertEqual(bst.root.data, 20)
        self.assertEqual(
            bst.inorder_traversal(), [10, 20, 30]
        )


if __name__ == "__main__":
    unittest.main()

