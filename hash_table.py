class HashTable:
    def __init__(self, ukuran=10):
        self.ukuran = ukuran
        self.tabel = [[] for _ in range(ukuran)]
        self.jumlah_data = 0

    # Fungsi hash
    def fungsi_hash(self, id_anggota):
        return hash(id_anggota) % self.ukuran

    # Menambahkan anggota
    def tambah(self, data):
        id_anggota = data["id"]
        indeks = self.fungsi_hash(id_anggota)

        for item in self.tabel[indeks]:
            if item["id"] == id_anggota:
                print("ID anggota sudah terdaftar.")
                return

        self.tabel[indeks].append(data)
        self.jumlah_data += 1

    # Mencari anggota
    def cari(self, id_anggota):
        indeks = self.fungsi_hash(id_anggota)

        for item in self.tabel[indeks]:
            if item["id"] == id_anggota:
                return item

        return None

    # Menampilkan pencarian
    def tampilkan_pencarian(self, id_anggota):
        hasil = self.cari(id_anggota)

        if hasil:
            print("\n=== DATA ANGGOTA DITEMUKAN ===")
            print("ID     :", hasil["id"])
            print("Nama   :", hasil["nama"])
            print("Alamat :", hasil["alamat"])
            print("No HP  :", hasil["no_hp"])

        else:
            print("Anggota tidak ditemukan.")

    # Menampilkan seluruh Hash Table
    def tampilkan(self):
        print("\n=== DATA HASH TABLE ===")

        if self.is_empty():
            print("Hash Table masih kosong.")
            return

        for indeks, data in enumerate(self.tabel):
            if data:
                print(f"Indeks {indeks}:")

                for anggota in data:
                    print(anggota)

    # Menghapus anggota
    def hapus(self, id_anggota):
        indeks = self.fungsi_hash(id_anggota)

        for item in self.tabel[indeks]:
            if item["id"] == id_anggota:
                self.tabel[indeks].remove(item)
                self.jumlah_data -= 1

                print("Anggota berhasil dihapus.")
                return

        print("Anggota tidak ditemukan.")

    # Menghitung data
    def ukuran_data(self):
        return self.jumlah_data

    # Mengecek kosong
    def is_empty(self):
        return self.jumlah_data == 0