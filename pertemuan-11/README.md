# INF105-StrukturData-250403010001
## Praktikum Pertemuan 11
### Identitas Mahasiswa
* **Nama:** Raffael Augustian Fathir
* **NIM:** 250403010001
* **Kelas:** A

---

## Jawaban Pertanyaan & Hasil Eksekusi

### 1. Simetri pada Adjacency Matrix (Undirected vs Directed)
Pada graf tidak berarah (*undirected*), matriks memiliki pola simetri terhadap diagonal utama karena hubungan antara dua simpul berlaku dua arah. Jika simpul `0` terhubung dengan simpul `1`, maka simpul `1` juga terhubung dengan simpul `0`. Oleh karena itu, nilai matriks pada posisi `[0][1]` sama dengan `[1][0]`.

Ketika parameter `directed=True` diaktifkan, hubungan hanya dicatat berdasarkan arah yang ditentukan. Misalnya, jika simpul `0` menuju simpul `1`, belum tentu simpul `1` menuju simpul `0`. Akibatnya, matriks tidak harus memiliki pola simetri.

**Hasil Eksekusi 1:**

![Hasil 1 - Adjacency Matrix](./png/hasil_1.png)

---

### 2. Penandaan `visited.add(neighbor)` Saat Enqueue pada BFS
Perintah `visited.add(neighbor)` harus dilakukan ketika simpul dimasukkan ke dalam antrean (*enqueue*) agar simpul tersebut langsung ditandai sebagai simpul yang sudah ditemukan. Hal ini penting karena dalam graf, satu simpul dapat terhubung dengan beberapa simpul lainnya. Jika penandaan baru dilakukan ketika simpul dikeluarkan dari antrean (*dequeue*), simpul yang sama dapat dimasukkan berkali-kali melalui hubungan yang berbeda. Akibatnya, antrean menjadi tidak efisien dan proses penelusuran dapat mengalami pengulangan yang tidak diperlukan. Dengan menandai simpul saat *enqueue*, setiap simpul cukup dimasukkan ke dalam antrean satu kali sehingga proses BFS lebih teratur dan terhindar dari *infinite loop*.

**Hasil Eksekusi 2:**

![Hasil 2 - BFS dan DFS](./png/hasil_2.png)

---

### 3. Mengapa BFS Menjamin Jalur Terpendek (Jumlah Sisi / Hop)
BFS menjamin ditemukannya jalur terpendek berdasarkan jumlah sisi karena algoritma ini melakukan penelusuran secara bertingkat, dimulai dari simpul yang paling dekat dengan simpul awal. BFS memeriksa seluruh kemungkinan jalur dengan jumlah sisi yang lebih sedikit terlebih dahulu sebelum melanjutkan ke jalur yang lebih jauh.

Dengan cara tersebut, ketika tujuan ditemukan, jalur yang diperoleh merupakan jalur dengan jumlah sisi paling sedikit. Sementara itu, DFS menelusuri satu jalur sedalam mungkin sebelum mencoba jalur lainnya. Akibatnya, DFS dapat menemukan jalur yang lebih panjang terlebih dahulu meskipun sebenarnya terdapat jalur lain yang lebih pendek.

**Hasil Eksekusi 3:**

![Hasil 3 - Deteksi Siklus dan Jalur Terpendek](./png/hasil_3.png)

---

### 4. Hasil Pengujian Otomatis (`unittest`)

![Hasil Pengujian Unittest](./png/hasil_unittest.png)
