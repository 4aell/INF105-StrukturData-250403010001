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

---

# INF105-StrukturData-250403010001
## Studi Kasus 12: Sistem Antrean Triage IGD "RS Kanjuruhan Medika" 

## Deskripsi Kasus & Data Masukan
Sistem antrean lama menggunakan *Queue* biasa (FIFO) sehingga pasien keluhan ringan yang datang lebih awal berisiko dilayani lebih dulu dibandingkan pasien kritis. Sistem dirancang ulang menggunakan **Min-Heap di atas Array 1D** dengan *tuple* `(priority, counter, patient_name)`, di mana nilai prioritas lebih kecil berarti tingkat keparahan lebih tinggi (Level 1 = Resusitasi/Kritis hingga Level 5 = Non-Urgensi) dan `counter` (`0, 1, 2, ...`) berfungsi sebagai *tie-breaker* FIFO.

**Urutan kedatangan pasien (beserta `counter`):**
1. `(3, 0, "Andi - Demam Tinggi")`
2. `(5, 1, "Budi - Flu Ringan")`
3. `(1, 2, "Citra - Serangan Jantung")`
4. `(2, 3, "Deni - Patah Tulang")`
5. `(4, 4, "Eka - Luka Ringan")`
6. `(1, 5, "Fajar - Sesak Napas Berat")`

---

## Tahap 1: Unplugged Heap Tracing (Array 1D & Complete Binary Tree)

### 1. Memasukkan Pasien 1 sampai 5 (`Heapify Up` / Sift-Up)
* **Insert 1 — `(3, 0, "Andi")`:** *Append* di indeks `0`: `[(3,0) Andi]`. Sudah berada di *root* (`i = 0`).
* **Insert 2 — `(5, 1, "Budi")`:** *Append* di indeks `1`: `[(3,0) Andi, (5,1) Budi]`. Bandingkan dengan *parent* `(1 - 1) // 2 = 0` (`(3,0) Andi`): `(5,1) < (3,0)` bernilai `False`, tidak ada penukaran.
* **Insert 3 — `(1, 2, "Citra")`:** *Append* di indeks `2`: `[(3,0) Andi, (5,1) Budi, (1,2) Citra]`. Bandingkan dengan *parent* `0` (`(3,0) Andi`): `(1,2) < (3,0)` bernilai `True`, tukar indeks `2` dan `0` → `[(1,2) Citra, (5,1) Budi, (3,0) Andi]`.
* **Insert 4 — `(2, 3, "Deni")`:** *Append* di indeks `3`: `[(1,2) Citra, (5,1) Budi, (3,0) Andi, (2,3) Deni]`. Bandingkan dengan *parent* `1` (`(5,1) Budi`): `(2,3) < (5,1)` bernilai `True`, tukar indeks `3` dan `1` → `[(1,2) Citra, (2,3) Deni, (3,0) Andi, (5,1) Budi]`. Bandingkan `i = 1` dengan *parent* `0` (`(1,2) Citra`): `(2,3) < (1,2)` bernilai `False`, berhenti.
* **Insert 5 — `(4, 4, "Eka")`:** *Append* di indeks `4`: `[(1,2) Citra, (2,3) Deni, (3,0) Andi, (5,1) Budi, (4,4) Eka]`. Bandingkan dengan *parent* `1` (`(2,3) Deni`): `(4,4) < (2,3)` bernilai `False`, tidak ada penukaran.

**Complete Binary Tree (setelah pasien 1–5):**
```text
                [0] (1,2) Citra
               /               \
       [1] (2,3) Deni     [2] (3,0) Andi
       /           \
[3] (5,1) Budi  [4] (4,4) Eka
```

### 2. Memasukkan Pasien 6 — `(1, 5, "Fajar - Sesak Napas Berat")`
* *Append* di indeks `5`: `[(1,2) Citra, (2,3) Deni, (3,0) Andi, (5,1) Budi, (4,4) Eka, (1,5) Fajar]`.
* Bandingkan dengan *parent* `(5 - 1) // 2 = 2` (`(3,0) Andi`): `(1,5) < (3,0)` bernilai `True`, tukar indeks `5` dan `2` → `[(1,2) Citra, (2,3) Deni, (1,5) Fajar, (5,1) Budi, (4,4) Eka, (3,0) Andi]`.
* Bandingkan `i = 2` (`(1,5) Fajar`) dengan *parent* `0` (`(1,2) Citra`): prioritas sama (`1 == 1`), lalu *tie-breaker* membandingkan `counter` (`5 < 2` bernilai `False`). Proses berhenti sehingga **Citra tetap di indeks `0`** dan tidak tergeser oleh Fajar.

**Complete Binary Tree (setelah pasien 1–6):**
```text
                [0] (1,2) Citra
               /               \
       [1] (2,3) Deni     [2] (1,5) Fajar
       /           \          /
[3] (5,1) Budi  [4] (4,4) Eka [5] (3,0) Andi
```

### 3. Dua Kali Operasi `extract_min()` (`Heapify Down` / Sift-Down)

**`extract_min()` ke-1 — Melayani `(1, "Citra - Serangan Jantung")`:**
1. Ambil *root* indeks `0` (`(1,2) Citra`), pindahkan elemen terakhir indeks `5` (`(3,0) Andi`) ke indeks `0` (`n = 5`): `[(3,0) Andi, (2,3) Deni, (1,5) Fajar, (5,1) Budi, (4,4) Eka]`.
2. Evaluasi `i = 0` (`(3,0) Andi`): anak kiri `1` (`(2,3) Deni`), anak kanan `2` (`(1,5) Fajar`). Nilai terkecil ada di indeks `2` (`(1,5) Fajar`), tukar indeks `0` dan `2` → `[(1,5) Fajar, (2,3) Deni, (3,0) Andi, (5,1) Budi, (4,4) Eka]`.
3. Evaluasi `i = 2`: anak kiri (`5`) dan kanan (`6`) di luar jangkauan (`n = 5`), proses *sift-down* selesai.

```text
                [0] (1,5) Fajar
               /               \
       [1] (2,3) Deni     [2] (3,0) Andi
       /           \
[3] (5,1) Budi  [4] (4,4) Eka
```

**`extract_min()` ke-2 — Melayani `(1, "Fajar - Sesak Napas Berat")`:**
1. Ambil *root* indeks `0` (`(1,5) Fajar`), pindahkan elemen terakhir indeks `4` (`(4,4) Eka`) ke indeks `0` (`n = 4`): `[(4,4) Eka, (2,3) Deni, (3,0) Andi, (5,1) Budi]`.
2. Evaluasi `i = 0` (`(4,4) Eka`): anak kiri `1` (`(2,3) Deni`), anak kanan `2` (`(3,0) Andi`). Nilai terkecil ada di indeks `1` (`(2,3) Deni`), tukar indeks `0` dan `1` → `[(2,3) Deni, (4,4) Eka, (3,0) Andi, (5,1) Budi]`.
3. Evaluasi `i = 1`: anak kiri `3` (`(5,1) Budi`), anak kanan (`4`) di luar jangkauan (`n = 4`). Karena `(4,4) < (5,1)`, tidak ada penukaran dan proses *sift-down* selesai.

```text
                [0] (2,3) Deni
               /              \
       [1] (4,4) Eka     [2] (3,0) Andi
       /
[3] (5,1) Budi
```

---

## Tahap 2: Diskusi & Audit Bug Logika

### 1. Indeks Parent, Left Child, dan Right Child untuk `i = 4`
Dengan rumus *0-based index*, jika Fajar diasumsikan berada di indeks `i = 4`:
* **Parent:** `(i - 1) // 2 = (4 - 1) // 2 = 3 // 2 = 1`
* **Left Child:** `2 * i + 1 = 2 * 4 + 1 = 9`
* **Right Child:** `2 * i + 2 = 2 * 4 + 2 = 10`

*(Catatan: pada hasil tracing aktual Tahap 1.2 di atas, Fajar berada di indeks `2` sebagai anak kanan Citra di indeks `0`; perhitungan `i = 4` di atas menjawab pertanyaan matematis sesuai soal.)*

### 2. Alasan Pemindahan Elemen Terakhir ke Indeks `0` + Sift-Down pada `extract_min()`
1. **Efisiensi waktu ($O(\log N)$ vs $O(N)$):** Menghapus indeks `0` lalu menggeser seluruh sisa elemen ke kiri memakan waktu $O(N)$. Sebaliknya, `pop()` elemen paling akhir dan meletakkannya di indeks `0` berjalan dalam $O(1)$, lalu `_heapify_down(0)` hanya melintasi maksimal tinggi pohon ($\lfloor \log_2 N \rfloor$), sehingga total kompleksitas tetap $O(\log N)$.
2. **Menjaga bentuk *Complete Binary Tree* dan relasi *parent-child*:** Menghapus elemen terakhir tidak menyisakan celah di tengah array. Menggeser elemen ke kiri secara naif justru merusak pemetaan indeks *parent-child* sehingga properti *Min-Heap* tidak lagi valid dan pohon harus disusun ulang.

---

## Tahap 3: Simulasi Python & Hasil Eksekusi

Implementasi memperluas `TaskPriorityQueue` dari `praktikum_12.py` dengan menambahkan fitur darurat `peek_next_patient()` berbasis `self._heap.peek()` berkinerja $O(1)$ tanpa menghapus pasien dari antrean.

**Urutan pasien yang dilayani:**
1. `(1, 'Citra - Serangan Jantung')`
2. `(1, 'Fajar - Sesak Napas Berat')`
3. `(2, 'Deni - Patah Tulang')`
4. `(3, 'Andi - Demam Tinggi')`
5. `(4, 'Eka - Luka Ringan')`
6. `(5, 'Budi - Flu Ringan')`

**Hasil Eksekusi Program:**

![Hasil Simulasi Studi Kasus 12](./png/Hasil-studi-kasus.png)