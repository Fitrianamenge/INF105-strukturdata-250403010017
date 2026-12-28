# Pertemuan 12 - Binary Heap & Priority Queue

## Dokumentasi Output
Tugas 1 MinHeap:
Isi array internal MinHeap: [10, 20, 30, 40, 50, 60]
extract_min ke-1: 10
extract_min ke-2: 20
Isi array setelah extract: [30, 40, 50, 60]

Tugas 2 MaxHeap dan Heap Sort:
Isi array internal MaxHeap: [90, 80, 70, 30, 10, 60, 50]
Heap Sort [38, 27, 43, 3, 9, 82, 10]: [3, 9, 10, 27, 38, 43, 82]

Tugas 3 CPU Task Scheduling:
(1, Interrupt Keyboard)
(1, Handle Memory Fault)
(2, Render Frame UI)
(3, Compile Kode User)
(5, Update Antivirus)

Tugas 4 Unit Test: Ran 9 tests, OK

## Trace Array
Insert 40: [40]
Insert 20: [20, 40]
Insert 60: [20, 40, 60]
Insert 10: [10, 20, 60, 40]
Insert 50: [10, 20, 60, 40, 50]
Insert 30: [10, 20, 30, 40, 50, 60]
extract_min menghasilkan 10, array menjadi [20, 40, 30, 60, 50]
extract_min menghasilkan 20, array menjadi [30, 40, 50, 60]

## Jawaban Analisis
1. Insert dan extract_min/extract_max berjalan O(log N) karena
   elemen hanya bergerak naik atau turun mengikuti tinggi pohon.
2. Peek berjalan O(1) karena elemen terkecil MinHeap dan terbesar
   MaxHeap selalu berada di root, yaitu indeks 0.
3. Heap Sort berjalan O(N log N) karena N elemen dimasukkan ke
   heap lalu dikeluarkan satu per satu, masing-masing O(log N).
4. Pada TaskPriorityQueue digunakan tuple (priority, counter,
   task_name) agar tugas dengan prioritas sama keluar sesuai
   urutan masuk.
5. Heap lebih efisien daripada list terurut untuk Priority Queue
   karena insert pada list terurut O(N), sedangkan heap O(log N).