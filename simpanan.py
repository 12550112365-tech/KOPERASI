class Simpanan:
    def __init__(self):
        self.data_simpanan = []

    def setor_simpanan(self, anggota):
        print("\n=== SETOR SIMPANAN ===")
        id_anggota = input("ID Anggota: ")

        data = anggota.cari_anggota(id_anggota)

        if not data:
            print("Anggota tidak ditemukan.")
            return

        try:
            jumlah_input = input("Jumlah setoran: ")

            jumlah_input = jumlah_input.replace("Rp", "")
            jumlah_input = jumlah_input.replace(".", "")
            jumlah_input = jumlah_input.replace(",", "")
            jumlah_input = jumlah_input.strip()

            jumlah = int(jumlah_input)

            if jumlah <= 0:
                print("Jumlah harus lebih dari 0.")
                return

            simpanan = {
                "id_anggota": id_anggota,
                "nama": data["nama"],
                "jenis": "Setoran",
                "jumlah": jumlah
            }

            self.data_simpanan.append(simpanan)
            print("Setoran berhasil disimpan!")

        except ValueError:
            print("Masukkan jumlah dalam angka.")

    def tarik_simpanan(self, anggota):
        print("\n=== TARIK SIMPANAN ===")
        id_anggota = input("ID Anggota: ")

        data = anggota.cari_anggota(id_anggota)

        if not data:
            print("Anggota tidak ditemukan.")
            return

        saldo = self.hitung_saldo(id_anggota)

        print("Saldo saat ini: Rp", saldo)

        try:
            jumlah = int(input("Jumlah penarikan: Rp"))

            if jumlah <= 0:
                print("Jumlah harus lebih dari 0.")
                return

            if jumlah > saldo:
                print("Saldo tidak mencukupi.")
                return

            simpanan = {
                "id_anggota": id_anggota,
                "nama": data["nama"],
                "jenis": "Penarikan",
                "jumlah": jumlah
            }

            self.data_simpanan.append(simpanan)
            print("Penarikan berhasil!")

        except ValueError:
            print("Masukkan jumlah dalam angka.")

    def hitung_saldo(self, id_anggota):
        saldo = 0

        for transaksi in self.data_simpanan:
            if transaksi["id_anggota"] == id_anggota:
                if transaksi["jenis"] == "Setoran":
                    saldo += transaksi["jumlah"]
                else:
                    saldo -= transaksi["jumlah"]

        return saldo

    def tampilkan_simpanan(self):
        print("\n=== RIWAYAT SIMPANAN ===")

        if not self.data_simpanan:
            print("Belum ada transaksi simpanan.")
            return

        for transaksi in self.data_simpanan:
            print("----------------------")
            print("ID Anggota :", transaksi["id_anggota"])
            print("Nama       :", transaksi["nama"])
            print("Jenis      :", transaksi["jenis"])
            print("Jumlah     : Rp", transaksi["jumlah"])