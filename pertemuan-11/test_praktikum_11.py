import unittest

from custom_queue import LinkedQueue
from praktikum_11 import GraphList, GraphMatrix

class TestGraphMatrix(unittest.TestCase):
    def setUp(self):
        self.gm = GraphMatrix(4, directed=False)
        self.gm.add_edge(0, 1)
        self.gm.add_edge(1, 2)

    def test_add_edge_undirected(self):
        self.assertEqual(self.gm.matrix[0][1], 1)
        self.assertEqual(self.gm.matrix[1][0], 1)

    def test_is_adjacent(self):
        self.assertTrue(self.gm.is_adjacent(0, 1))
        self.assertFalse(self.gm.is_adjacent(0, 3))

    def test_remove_edge(self):
        self.gm.remove_edge(0, 1)
        self.assertFalse(self.gm.is_adjacent(0, 1))
        self.assertFalse(self.gm.is_adjacent(1, 0))

    def test_invalid_vertex(self):
        with self.assertRaises(IndexError):
            self.gm.add_edge(0, 99)

class TestGraphList(unittest.TestCase):
    def setUp(self):
        self.gl = GraphList(directed=False)
        for u, v in [("Malang", "Surabaya"), ("Malang", "Blitar"),
                     ("Surabaya", "Gresik"), ("Blitar", "Kediri")]:
            self.gl.add_edge(u, v)

    def test_bfs_order(self):
        self.assertEqual(
            self.gl.bfs("Malang"),
            ["Malang", "Surabaya", "Blitar", "Gresik", "Kediri"],
        )

    def test_dfs_contains_all(self):
        result = self.gl.dfs("Malang")
        self.assertEqual(result[0], "Malang")
        self.assertEqual(set(result),
                         {"Malang", "Surabaya", "Blitar", "Gresik", "Kediri"})

    def test_bfs_invalid_start(self):
        with self.assertRaises(ValueError):
            self.gl.bfs("Jakarta")

    def test_shortest_path(self):
        self.assertEqual(
            self.gl.shortest_path_bfs("Malang", "Kediri"),
            ["Malang", "Blitar", "Kediri"],
        )

    def test_has_cycle(self):
        self.assertFalse(self.gl.has_cycle_undirected())
        self.gl.add_edge("Gresik", "Kediri")
        self.assertTrue(self.gl.has_cycle_undirected())

class TestLinkedQueue(unittest.TestCase):
    def test_enqueue_dequeue_fifo(self):
        q = LinkedQueue()
        q.enqueue("A")
        q.enqueue("B")
        self.assertEqual(q.dequeue(), "A")
        self.assertEqual(q.dequeue(), "B")
        self.assertTrue(q.is_empty())

    def test_dequeue_empty(self):
        q = LinkedQueue()
        with self.assertRaises(IndexError):
            q.dequeue()

if __name__ == "__main__":
    unittest.main()