class Queue:
    def __init__(self):
        self.data = []
        self.front = 0

    # Menambahkan data ke belakang antrean
    def enqueue(self, data):
        self.data.append(data)
        print("Pinjaman berhasil masuk ke antrean.")

    # Mengambil data paling depan
    def dequeue(self):
        if self.is_empty():
            print("Antrean masih kosong.")
            return None

        data = self.data[self.front]
        self.front += 1

        if self.front == len(self.data):
            self.data = []
            self.front = 0

        return data

    # Melihat data paling depan
    def peek(self):
        if self.is_empty():
            print("Antrean kosong.")
            return None

        return self.data[self.front]

    # Mengecek antrean kosong
    def is_empty(self):
        return self.front == len(self.data)

    # Menghitung jumlah antrean
    def ukuran(self):
        return len(self.data) - self.front

    # Menampilkan antrean
    def tampilkan(self):
        print("\n=== ANTREAN PINJAMAN ===")

        if self.is_empty():
            print("Antrean kosong.")
            return

        nomor = 1

        for i in range(self.front, len(self.data)):
            pinjaman = self.data[i]

            print(
                f"{nomor}. {pinjaman['nama']} - "
                f"{pinjaman['id_pinjaman']} - "
                f"Rp{pinjaman['jumlah']}"
            )

            nomor += 1

        print("Jumlah antrean:", self.ukuran())

    # Mengosongkan antrean
    def kosongkan(self):
        self.data = []
        self.front = 0
        print("Antrean berhasil dikosongkan.")