# INF105-StrukturData-250403010001
## Praktikum 12: Implementasi Binary Heap (Min/Max-Heap), Heapify Up/Down, & ADT Priority Queue

### Identitas Mahasiswa
* **Nama:** Raffael Augustian Fathir
* **NIM:** 250403010001
* **Kelas:** A

---

## Jawaban Pertanyaan & Hasil Eksekusi

### 1. Representasi Binary Heap dengan Array 1D
Struktur *Binary Heap* sangat ideal direpresentasikan menggunakan *Array 1D* tanpa *pointer* (`left`/`right`) karena sifatnya yang selalu berupa *Complete Binary Tree*, yaitu terisi berurutan dari atas ke bawah dan dari kiri ke kanan tanpa celah kosong di tengah. Akibatnya, seluruh indeks array terpakai secara padat tanpa slot yang terbuang, berbeda dengan *Binary Search Tree* yang bisa miring (*skewed*) sehingga boros ruang jika dipaksakan ke dalam array.

Selain itu, penggunaan *Array 1D* menghemat memori karena tidak membutuhkan *overhead pointer* pada setiap simpul. Relasi induk dan anak dapat dihitung langsung dalam waktu $O(1)$ melalui rumus indeks *0-based* (`parent = (i - 1) // 2`, `left = 2 * i + 1`, dan `right = 2 * i + 2`). Elemen yang tersimpan berdampingan di memori (*contiguous*) juga meningkatkan *cache locality* CPU sehingga proses perbandingan dan penukaran pada `_heapify_up()` maupun `_heapify_down()` berjalan lebih cepat.

**Hasil Eksekusi 1:**

![Hasil 1 - MinHeap](./png/hasil-1.png)

---

### 2. Trace Perubahan Array Max-Heap pada `insert(95)` dan `extract_max()`
Diketahui isi awal *Max-Heap Array* adalah `[90, 80, 70, 30, 10, 60, 50]`.

**Tahap A — Operasi `insert(95)` (`_heapify_up`):**
1. Tambahkan `95` di indeks paling akhir (`i = 7`): `[90, 80, 70, 30, 10, 60, 50, 95]`
2. Bandingkan `i = 7` (`95`) dengan *parent* `(7 - 1) // 2 = 3` (`30`). Karena `95 > 30`, tukar indeks `7` dan `3`: `[90, 80, 70, 95, 10, 60, 50, 30]`
3. Bandingkan `i = 3` (`95`) dengan *parent* `(3 - 1) // 2 = 1` (`80`). Karena `95 > 80`, tukar indeks `3` dan `1`: `[90, 95, 70, 80, 10, 60, 50, 30]`
4. Bandingkan `i = 1` (`95`) dengan *parent* `(1 - 1) // 2 = 0` (`90`). Karena `95 > 90`, tukar indeks `1` dan `0`: `[95, 90, 70, 80, 10, 60, 50, 30]`
5. `i = 0` sudah berada di posisi *root*, proses `_heapify_up()` selesai.

**Tahap B — Operasi `extract_max()` (`_heapify_down`):**
1. Ambil nilai maksimum di *root* (`95`), keluarkan elemen terakhir (`30`), lalu tempatkan di indeks `0`: `[30, 90, 70, 80, 10, 60, 50]`
2. Evaluasi `i = 0` (`30`): anak kiri indeks `1` (`90`), anak kanan indeks `2` (`70`). Nilai terbesar berada di indeks `1` (`90 > 30`), tukar indeks `0` dan `1`: `[90, 30, 70, 80, 10, 60, 50]`
3. Evaluasi `i = 1` (`30`): anak kiri indeks `3` (`80`), anak kanan indeks `4` (`10`). Nilai terbesar berada di indeks `3` (`80 > 30`), tukar indeks `1` dan `3`: `[90, 80, 70, 30, 10, 60, 50]`
4. Evaluasi `i = 3` (`30`): indeks anak kiri (`7`) dan kanan (`8`) sudah melebihi panjang array (`n = 7`), artinya `30` sudah berada di posisi daun (*leaf*). Proses `_heapify_down()` selesai dan nilai `95` dikembalikan.

Isi array akhir setelah kedua operasi adalah `[90, 80, 70, 30, 10, 60, 50]`.

**Hasil Eksekusi 2:**

![Hasil 2 - MaxHeap dan Heap Sort](./png/hasil-2.png)

---

### 3. Peran `self._counter` sebagai Tie-Breaker pada `TaskPriorityQueue`
Variabel `self._counter` disertakan di dalam tuple `(priority, self._counter, task_name)` karena Python membandingkan tuple secara berurutan dari elemen pertama hingga terakhir (*lexicographical comparison*). Karena nilai `self._counter` selalu bertambah satu setiap kali tugas ditambahkan (`0, 1, 2, ...`), angka tersebut dijamin unik dan bertindak sebagai pemecah seri (*tie-breaker*) saat dua tugas memiliki prioritas yang sama. Dengan demikian, tugas yang masuk lebih awal memiliki nilai *counter* lebih kecil sehingga keluar terlebih dahulu dan antrean tetap stabil mengikuti urutan FIFO (*First-In, First-Out*).

Jika `self._counter` tidak disertakan dan terdapat dua tugas berprioritas sama, Python akan langsung membandingkan elemen `task_name`. Untuk tugas bertipe *string*, urutan FIFO akan rusak karena beralih menjadi urutan alfabetis—misalnya `"Handle Memory Fault"` akan keluar lebih dulu daripada `"Interrupt Keyboard"` meskipun `"Interrupt Keyboard"` masuk lebih awal. Sementara jika elemen setelah `priority` berupa objek kustom atau `dict` yang tidak mendukung operator `<`, program akan berhenti dengan galat `TypeError`.

**Hasil Eksekusi 3:**

![Hasil 3 - TaskPriorityQueue CPU Scheduling](./png/hasil-3.png)

---

### 4. Hasil Pengujian Otomatis (`unittest`)

![Hasil Pengujian Unittest](./png/hasil-unittest.png)
