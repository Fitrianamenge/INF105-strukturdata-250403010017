Nama : Maria Fitriana Menge
Nim : 250403010017


## Dokumentasi tugas 1
![Hasil Tugas 1](screenshot/hasil_tugas_1.png)

## Jawaban: Analisis 1

Berdasarkan struktur Binary Tree yang telah dibuat, pohon tersebut termasuk kategori Complete Binary Tree.

Alasan teknisnya adalah:
1. Full Binary Tree: Tidak termasuk Full Binary Tree karena setiap simpul harus memiliki 0 atau 2 anak. Pada pohon tersebut, simpul C hanya memiliki satu anak, yaitu F.
2. Complete Binary Tree: Termasuk Complete Binary Tree karena semua level sebelum level terakhir terisi penuh. Pada level terakhir, simpul D, E, dan F menempati posisi dari kiri ke kanan tanpa ada posisi kosong yang mendahului simpul yang terisi.
3. Perfect Binary Tree: Tidak termasuk Perfect Binary Tree karena tidak semua simpul internal memiliki dua anak dan semua daun tidak berada pada level yang sama.
4. Skewed Binary Tree: Tidak termasuk Skewed Binary Tree karena pohon memiliki percabangan ke kiri dan kanan, bukan hanya satu arah.
Jadi, berdasarkan susunan simpulnya, pohon tersebut termasuk **Complete Binary Tree**.


## dokumentasi tugas 2

![Hasil Running Tugas 2](screenshot/hasil_tugas_2.png)

## Jawaban Analisis 2
Algoritma penghitungan ukuran total folder dan penghapusan direktori wajib menggunakan Post-Order Traversal (LRN) karena proses dilakukan dari folder anak terlebih dahulu, kemudian folder induk.

Pada penghitungan ukuran folder, semua ukuran berkas dan subfolder harus dihitung terlebih dahulu sebelum dijumlahkan ke folder utama.

Pada penghapusan direktori, seluruh isi folder harus dihapus terlebih dahulu sebelum folder induknya dihapus.


## Dokumentasi tugas 3

![Hasil Tugas 3](screenshot/hasil_tugas_3.png)

## Jawaban Analisis 3

Tidak selalu. Binary Tree tidak dapat direkonstruksi secara unik hanya menggunakan Pre-Order dan Post-Order karena bisa terdapat dua bentuk pohon yang berbeda tetapi memiliki hasil traversal yang sama.

Contohnya:

Pohon Pertama:

    A
   /
  B

Pohon Kedua:

  A
   \
    B

Kedua pohon tersebut memiliki hasil traversal yang sama:

Pre-Order: ['A', 'B']

Post-Order: ['B', 'A']

Walaupun bentuk kedua pohon berbeda, urutan Pre-Order dan Post-Order tetap sama.

## Dokumentasi tugas 4

![Hasil Unit Testing Tugas 4](screenshot/Hasil%20Unit%20Testing%20Tugas%204.png)