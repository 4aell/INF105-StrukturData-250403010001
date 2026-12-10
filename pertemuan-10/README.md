# Praktikum 10

## Identitas Mahasiswa
* **Nama:** Raffael Augustian Fathir
* **NIM:** 250403010001
* **Mata Kuliah:** INF105 Struktur Data

---

## Hasil Eksekusi Program & Pengujian (`unittest`)

### 1. Eksekusi Program Utama (`praktikum_10.py`)
![Output Praktikum 10](./output_praktikum_10.png)

### 2. Pengujian Otomatis (`test_praktikum_10.py`)
![Output Unittest 10](./output_unittest_10.png)

---

**Jawaban Analisis No.1**
Terjadi karena adanya kombinasi antara aturan invarian BST saat penyisipan (insert) dan pola kunjungan In-Order (Left -> Node -> Right):
* Aturan Invarian BST: Setiap kali elemen baru disisipkan, nilai yang lebih kecil dari induknya selalu ditempatkan di subtree kiri (key < node.key), sedangkan nilai yang lebih besar selalu ditempatkan di subtree kanan (key > node.key).
* Pola Kunjungan L-N-R: Algoritma inorder_traversal() selalu menelusuri cabang kiri terdalam terlebih dahulu (Left = kelompok nilai terkecil), lalu membaca simpul induknya (Node = nilai menengah), dan terakhir menelusuri cabang kanan (Right = kelompok nilai terbesar).

---

**Jawaban Analisis No.2**
* Letak In-Order Predecessor: Berada pada simpul dengan nilai kunci terbesar di subtree kiri dari simpul yang dihapus secara struktural dapat ditemukan dengan melangkah satu kali ke anak kiri, lalu menelusuri pointer anak kanan terus-menerus hingga mentok di simpul paling kanan.
* Alasan Properti Validitas BST Tetap Terjaga: Dalam urutan terurut ascending hasil penelusuran In-Order, hanya ada dua kandidat nilai yang posisinya tepat bertetangga dengan simpul target yang dihapus:
1. In-Order Predecessor adalah nilai terbesar yang posisinya masih lebih kecil daripada simpul target. Jika naik menggantikan posisi simpul target, maka seluruh elemen lain di subtree kiri tetap lebih kecil darinya, dan seluruh elemen di subtree kanan otomatis lebih besar darinya.
2. In-Order Successor adalah nilai terkecil yang posisinya masih lebih besar daripada simpul target. Jika naik menggantikan simpul target, maka seluruh elemen di subtree kiri otomatis lebih kecil darinya, dan seluruh elemen sisa di subtree kanan dijamin tetap lebih besar darinya.

---

**Jawaban Analisis No.3**
Pustaka standar modern memilih Red-Black Tree dibandingkan AVL Tree karena pertimbangan efisiensi pada beban kerja campuran (general-purpose CRUD):
* Biaya Rebalancing (Rotasi) yang Lebih Murah saat insert dan delete: AVL Tree menerapkan syarat keseimbangan yang sangat ketat. Akibatnya, saat terjadi penyisipan atau penghapusan data, AVL Tree sering memicu rangkaian rotasi yang merambat naik hingga ke root. Sedangkan, Red-Black Tree memiliki aturan keseimbangan yang lebih longgar, sehingga operasi insert membutuhkan maksimal 2 rotasi dan delete membutuhkan maksimal 3 rotasi, sisanya cukup perubahan atribut warna simpul.
* Keseimbangan Performa Baca dan Tulis: Dalam aplikasi umum, frekuensi operasi modifikasi (insert/delete) dan pencarian berjalan beriringan. Keunggulan kecepatan pencarian AVL Tree yang hanya sedikit lebih tinggi tidak sebanding dengan mahalnya biaya penyeimbangan ulang setiap kali data dimodifikasi. AVL Tree hanya lebih unggul pada skenario read-heavy.
* Efisiensi Memori: Red-Black Tree hanya memerlukan 1 bit informasi tambahan per simpul untuk menyimpan status warna (Merah/Hitam), sedangkan AVL Tree umumnya menyimpan nilai tinggi atau balance factor bertipe integer pada setiap simpul.