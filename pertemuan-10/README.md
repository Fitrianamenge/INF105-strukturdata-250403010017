Identitas Mahasiswa

Nama: Maria Fitriana Menge

NIM: 250403010017

Kelas: B



## Diagram Binary Search Tree (BST) – Hasil Insert Data

          50
         /  \
        30   70
       / \   / \
      20 40 60 80

## Dokumentasi Screenshot

### 1. Output Insert dan Search BST

![Output Insert dan Search BST](screenshot/01_output_insert_search.png)


### Analisis 1

Operasi `inorder_traversal()` pada Binary Search Tree (BST) selalu menghasilkan urutan elemen dari kecil ke besar (*ascending*) karena mengikuti aturan struktur BST, yaitu nilai pada simpul sebelah kiri lebih kecil daripada simpul induk, sedangkan nilai pada simpul sebelah kanan lebih besar daripada simpul induk.

Proses In-Order Traversal dilakukan dengan urutan Left – Node – Right (L-N-R), yaitu mengunjungi subtree kiri terlebih dahulu, kemudian simpul induk, dan terakhir subtree kanan. Dengan mengikuti urutan tersebut, setiap nilai akan dikunjungi secara berurutan dari yang terkecil hingga terbesar.

Oleh karena itu, meskipun data dimasukkan dengan urutan yang berbeda-beda, hasil `inorder_traversal()` tetap terurut secara ascending selama struktur BST memenuhi aturan pengurutannya.


## Dokumentasi Screenshot
![Output Delete BST](screenshot/02_output_delete.png)


### Analisis 2

In-Order Predecessor adalah node dengan nilai terbesar pada subtree kiri dari suatu node. Cara menemukannya adalah dengan bergerak ke subtree kiri, kemudian terus ke kanan hingga tidak ditemukan anak kanan lagi.

Penggunaan Successor atau Predecessor dapat menjaga validitas Binary Search Tree (BST) karena keduanya memenuhi aturan BST. Successor merupakan nilai terkecil pada subtree kanan, sedangkan Predecessor merupakan nilai terbesar pada subtree kiri. Dengan demikian, penggantian node tidak merusak aturan BST, yaitu nilai di sebelah kiri harus lebih kecil dan nilai di sebelah kanan harus lebih besar daripada node induk.



### Rotasi LL (Right Rotation)

**Sebelum rotasi:**

```text
      30
     /
    20
   /
  10
```

**Sesudah rotasi:**

```text
     20
    /  \
   10   30
```

### Rotasi RR (Left Rotation)

**Sebelum rotasi:**

```text
10
  \
   20
     \
      30
```

**Sesudah rotasi:**

```text
     20
    /  \
   10   30
```



### Screenshot Hasil Tugas 3

![Output Height dan Rotation](screenshot/03_output_height_rotation.png)



 ### Analisis 3

Struktur data Red-Black Tree digunakan pada `std::map` di C++ dan `TreeMap` di Java karena memiliki keseimbangan pohon yang lebih fleksibel dibandingkan AVL Tree.

AVL Tree memiliki keseimbangan yang lebih ketat sehingga proses pencarian dapat lebih cepat. Namun, ketika terjadi penambahan atau penghapusan data, AVL Tree dapat membutuhkan lebih banyak proses rotasi untuk menjaga keseimbangannya.

Red-Black Tree memiliki aturan keseimbangan yang lebih fleksibel sehingga proses insert dan delete umumnya lebih efisien. Oleh karena itu, Red-Black Tree lebih sering digunakan untuk penyimpanan data berbentuk key-value yang membutuhkan operasi pencarian, penambahan, dan penghapusan secara konsisten.


### Screenshot Hasil Pengujian tugas 4

![Output Unit Testing](screenshot/04_output_unittest.png)