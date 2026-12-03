# Praktikum 09

## Identitas Mahasiswa
* **Nama:** Raffael Augustian Fathir
* **NIM:** 250403010001
* **Mata Kuliah:** INF105 Struktur Data

---

## Hasil Ekseskusi Program & pengujian ('unittest')

### 1. Eksekusi Program Utama ('praktikum_09.py')
![Output Praktikum 09](./output_praktikum.png)

### 2. Pengujian ('test_praktikum_09.py')
![Output Unittest 09](./output_unittest.png)

---

## Jawaban Analisis

**Jawaban No.1:**
Pohon biner tersebut termasuk kategori **Complete Binary Tree**
* **Alasan sebagai Complete Binary Tree:** Seluruh level dari atas ke bawah terisi penuh kecuali level 2, dan seluruh simpul pada level terakhir ('D', 'E', dan 'F') terisi rapat dari arah kiri ke kanan tanpa ada celah kosong di sebelah kiri.
* **Alasan bukan kategori lain:**
    * Bukan **Full Binary Tree** karena simpul 'C' hanya memiliki 1 anak.
    * Bukan **Perfect Binary Tree** karena simpul daun ('D', 'E', 'F') teidak semuanya penuh hingga kapasitas maksimal 2 level, sedangkan pohon memiliki 6 simpul.
    * Bukan **Skewed Binary Tree karena pohon bercabang ke kiri dan ke kanan, tidak condong ke satu arah saja.

---

**Jawaban no.2:**
Karena dalam struktur hierarki direktori, sebuah folder induk (*parent*) bergantung pada isi di dalam sub-direktori dan berkas-berkas anaknya (*children*):
1. **Pada penghitungan ukuran direktori:** Sistem harus mengetahui ukuran seluruh berkas dan subfolder di bagian terdalam terlebih dahulu (*Left* dan *Right*) sebelum dapat menjumlahkannya menjadi total ukuran folder induk (*Node*). Jika menggunakan *Pre-Order*, sistem akan memproses induk terlebih dahulu saat nilai ukuran anak-anaknya belum dihitung.
2. **Pada penghapusan direktori:** Sistem operasi tidak dapat menghapus sebuah folder induk sebelum seluruh isi file dan subfolder di dalamnya dikosongkan/dihapus terlebih dahulu. Pola **Post-Order (LRN)** menjamin seluruh *child node* diproses dan dihapus sebelum *parent node*-nya dihapus, sehingga mencegah terjadinya *orphaned files* atau kebocoran referensi memori (*memory leak*).

---

**Jawaban no.3:**
**Tidak dapat direkonstruksi secara unik** (kecuali jika diketahui secara pasti bahwa pohon tersebut adalah *Full Binary Tree*). Tanpa urutan **In-Order**, kita tidak memiliki titik pemisah (*boundary*) untuk mengetahui apakah sebuah anak tunggal berada di cabang **kiri (*left child*)** atau cabang **kanan (*right child*)**.

**Contoh dua pohon berbeda dengan urutan yang sama:**
* **Pohon 1 (Condong ke Kiri):** Root `A`, dengan anak kiri `B` (`A.left = B`, `A.right = None`).
* **Pohon 2 (Condong ke Kanan):** Root `A`, dengan anak kanan `B` (`A.left = None`, `A.right = B`).

Kedua pohon di atas memiliki struktur yang berbeda, namun menghasilkan urutan traversal yang identik:
* **Pre-Order (NLR):** `['A', 'B']`
* **Post-Order (LRN):** `['B', 'A']`