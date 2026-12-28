import unittest

from praktikum_12 import (
    MinHeap,
    MaxHeap,
    heap_sort_ascending,
    TaskPriorityQueue,
)

class TestMinHeap(unittest.TestCase):
    def test_insert_dan_peek(self):
        heap = MinHeap()
        for val in [40, 20, 60, 10, 50, 30]:
            heap.insert(val)
        self.assertEqual(heap.peek(), 10)
        self.assertEqual(len(heap), 6)

    def test_extract_min_berurutan(self):
        heap = MinHeap()
        for val in [40, 20, 60, 10, 50, 30]:
            heap.insert(val)
        hasil = [heap.extract_min() for _ in range(6)]
        self.assertEqual(hasil, [10, 20, 30, 40, 50, 60])
        self.assertTrue(heap.is_empty())

    def test_extract_heap_kosong_error(self):
        heap = MinHeap()
        with self.assertRaises(IndexError):
            heap.extract_min()

class TestMaxHeap(unittest.TestCase):
    def test_extract_max_berurutan(self):
        heap = MaxHeap()
        for val in [90, 80, 70, 30, 10, 60, 50]:
            heap.insert(val)
        hasil = [heap.extract_max() for _ in range(7)]
        self.assertEqual(hasil, [90, 80, 70, 60, 50, 30, 10])

    def test_extract_heap_kosong_error(self):
        heap = MaxHeap()
        with self.assertRaises(IndexError):
            heap.extract_max()

class TestHeapSort(unittest.TestCase):
    def test_heap_sort_ascending(self):
        data = [38, 27, 43, 3, 9, 82, 10]
        self.assertEqual(
            heap_sort_ascending(data),
            [3, 9, 10, 27, 38, 43, 82],
        )

    def test_heap_sort_kosong(self):
        self.assertEqual(heap_sort_ascending([]), [])

class TestTaskPriorityQueue(unittest.TestCase):
    def test_urutan_prioritas(self):
        pq = TaskPriorityQueue()
        pq.insert_task(3, "Compile Kode User")
        pq.insert_task(1, "Interrupt Keyboard")
        pq.insert_task(5, "Update Antivirus")
        pq.insert_task(1, "Handle Memory Fault")
        pq.insert_task(2, "Render Frame UI")

        hasil = []
        while not pq.is_empty():
            hasil.append(pq.get_highest_priority_task())

        self.assertEqual(
            hasil,
            [
                (1, "Interrupt Keyboard"),
                (1, "Handle Memory Fault"),
                (2, "Render Frame UI"),
                (3, "Compile Kode User"),
                (5, "Update Antivirus"),
            ],
        )

    def test_antrean_kosong_error(self):
        pq = TaskPriorityQueue()
        with self.assertRaises(IndexError):
            pq.get_highest_priority_task()

if __name__ == "__main__":
    unittest.main()