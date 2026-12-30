from praktikum_12 import TaskPriorityQueue


class TriagePriorityQueue(TaskPriorityQueue):
    """Perluasan TaskPriorityQueue untuk Antrean Triage IGD."""

    def peek_next_patient(self):
        """Menampilkan pasien paling kritis tanpa menghapusnya O(1)."""
        if self.is_empty():
            raise IndexError("Antrean pasien kosong!")
        priority, _, patient_name = self._heap.peek()
        return (priority, patient_name)


if __name__ == "__main__":
    igd_queue = TriagePriorityQueue()

    daftar_pasien = [
        (3, "Andi - Demam Tinggi"),
        (5, "Budi - Flu Ringan"),
        (1, "Citra - Serangan Jantung"),
        (2, "Deni - Patah Tulang"),
        (4, "Eka - Luka Ringan"),
        (1, "Fajar - Sesak Napas Berat"),
    ]

    for prioritas, nama_pasien in daftar_pasien:
        igd_queue.insert_task(prioritas, nama_pasien)

    print("=== SIMULASI ANTREAN TRIAGE IGD RS KANJURUHAN MEDIKA ===")
    print("Isi Array _heap awal (setelah 6 pasien masuk):")
    print(igd_queue._heap._heap)

    print("\nFitur Darurat - peek_next_patient():")
    print(igd_queue.peek_next_patient())

    print("\n=== LAYANI 2 PASIEN PALING KRITIS (TRACE TAHAP 1.3) ===")
    pasien_1 = igd_queue.get_highest_priority_task()
    print("Dilayani #1:", pasien_1)
    print("Sisa _heap :", igd_queue._heap._heap)

    pasien_2 = igd_queue.get_highest_priority_task()
    print("Dilayani #2:", pasien_2)
    print("Sisa _heap :", igd_queue._heap._heap)

    print("\n=== PEEK BERIKUTNYA & SISA ANTREAN ===")
    print("Pasien paling kritis berikutnya:", igd_queue.peek_next_patient())
    while not igd_queue.is_empty():
        print("Dilayani   :", igd_queue.get_highest_priority_task())
