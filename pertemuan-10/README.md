Identitas Mahasiswa

Nama: Maria Fitriana Menge

NIM: 250403010017

Kelas: B


## Dokumentasi Screenshot

### 1. Output Insert dan Search BST

![Output Insert dan Search BST](screenshot/01_output_insert_search.png)


### Analisis 1

Operasi `inorder_traversal()` pada Binary Search Tree (BST) selalu menghasilkan urutan elemen dari kecil ke besar (*ascending*) karena mengikuti aturan struktur BST, yaitu nilai pada simpul sebelah kiri lebih kecil daripada simpul induk, sedangkan nilai pada simpul sebelah kanan lebih besar daripada simpul induk.

Proses In-Order Traversal dilakukan dengan urutan Left – Node – Right (L-N-R), yaitu mengunjungi subtree kiri terlebih dahulu, kemudian simpul induk, dan terakhir subtree kanan. Dengan mengikuti urutan tersebut, setiap nilai akan dikunjungi secara berurutan dari yang terkecil hingga terbesar.

Oleh karena itu, meskipun data dimasukkan dengan urutan yang berbeda-beda, hasil `inorder_traversal()` tetap terurut secara ascending selama struktur BST memenuhi aturan pengurutannya.