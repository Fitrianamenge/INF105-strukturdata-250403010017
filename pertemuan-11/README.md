LAPORAN PRAKTIKUM 11
PEMODELAN GRAF (ADJACENCY MATRIX & ADJACENCY LIST) DAN ALGORITMA TRAVERSAL (BFS & DFS)

IDENTITAS MAHASISWA

Nama: Maria Fitriana Menge
NIM: 250403010017
Kelas: (Isi kelas kamu)
Mata Kuliah: INF105 – Struktur Data
Dosen Pengampu: Abdul Aziz, M.Kom.

---

I. TUJUAN PRAKTIKUM

1. Mengimplementasikan graf menggunakan Adjacency Matrix.
2. Mengimplementasikan graf menggunakan Adjacency List.
3. Memahami algoritma Breadth-First Search (BFS) dan Depth-First Search (DFS).
4. Mendeteksi siklus pada graf.
5. Mencari jalur terpendek menggunakan BFS.
6. Melakukan pengujian program menggunakan unittest.

II. HASIL PRAKTIKUM

Tugas 1 – GraphMatrix (Adjacency Matrix)
Membuat graf tak berarah dengan 5 simpul (0 sampai 4) dan sisi:
- (0, 1)
- (0, 2)
- (1, 3)
- (2, 3)
- (3, 4)
Representasi graf dibuat menggunakan matriks dua dimensi berukuran 5 × 5.
Tugas 2 – GraphList, BFS, dan DFS
Membuat jaringan rute antarkota di Jawa Timur dengan hubungan:
- Malang – Surabaya
- Malang – Blitar
- Surabaya – Gresik
- Surabaya – Mojokerto
- Blitar – Kediri
- Mojokerto – Kediri
Hasil penelusuran berdasarkan urutan sisi yang dimasukkan:
BFS Malang:
Malang → Surabaya → Blitar → Gresik → Mojokerto → Kediri
DFS Malang:
Malang → Surabaya → Gresik → Mojokerto → Kediri → Blitar

Tugas 3 – Cycle Detection dan Shortest Path
Hasil deteksi siklus:
True
Artinya, jaringan kota memiliki siklus atau jalur yang membentuk putaran.
Jalur terpendek dari Malang menuju Kediri:
Malang → Blitar → Kediri
Jumlah langkah: 2 hop.

Tugas 4 – Pengujian Otomatis (Unittest)
Pengujian dilakukan menggunakan perintah:
"python -m unittest test_praktikum_11.py"
Hasil pengujian akan dicatat setelah program dijalankan.

## JAWABAN PERTANYAAN ANALISIS

# Analisis 1
Pada graf tak berarah, matriks memiliki pola simetris terhadap diagonal utama. Hal ini karena hubungan antara dua simpul berlaku dua arah. Contohnya, jika simpul 0 terhubung dengan simpul 1, maka simpul 1 juga terhubung dengan simpul 0.
Jika directed=True, pola simetris tidak harus terjadi karena hubungan memiliki arah tertentu. Sisi dari simpul 0 ke simpul 1 tidak otomatis berarti ada sisi dari simpul 1 ke simpul 0.
# Analisis 2
Perintah visited.add(neighbor) harus dijalankan ketika simpul dimasukkan ke dalam queue (enqueue), bukan ketika dikeluarkan (dequeue). Tujuannya agar simpul yang sama tidak dimasukkan berulang kali ke dalam antrean. Dengan begitu, proses BFS lebih efisien dan terhindar dari penelusuran berulang.
# Analisis 3
BFS menjamin ditemukannya jalur terpendek berdasarkan jumlah sisi karena BFS menelusuri graf berdasarkan tingkat jarak dari simpul awal. Simpul yang memiliki jarak lebih dekat akan dikunjungi terlebih dahulu.
Sedangkan DFS menelusuri satu jalur sedalam mungkin sebelum kembali ke jalur lain. Karena itu, DFS tidak menjamin jalur yang ditemukan merupakan jalur terpendek.
IV. KESIMPULAN
Berdasarkan praktikum ini, saya memahami cara merepresentasikan graf menggunakan Adjacency Matrix dan Adjacency List. Saya juga mempelajari algoritma BFS dan DFS, deteksi siklus, serta pencarian jalur terpendek menggunakan BFS.
Selain itu, pengujian menggunakan unittest membantu memastikan setiap fungsi program berjalan sesuai dengan yang diharapkan.
lll. DOKUMENTASI SCREENSHOT
1. Screenshot hasil eksekusi program praktikum_11.py
## 1. screenshoot hasil eksekusi program 
![Hasil Program](hasil_program.png)

2. Screenshot hasil pengujian unittest
## 2. Screenshoot hasil pengujian unittest 
![Hasil pengujian unittest](hasil_unittest.png)