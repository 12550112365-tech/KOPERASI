
class Anggota:
    def __init__(self):
        # Array/List untuk menyimpan data anggota
        self.data_anggota = []

    # ==============================
    # TAMBAH ANGGOTA
    # ==============================
    def tambah_anggota(self):
        print("\n=== TAMBAH ANGGOTA ===")

        id_anggota = input("ID Anggota: ").strip()

        if not id_anggota:
            print("ID anggota tidak boleh kosong!")
            return

        if self.cari_anggota(id_anggota):
            print("ID anggota sudah terdaftar!")
            return

        nama = input("Nama: ").strip()
        alamat = input("Alamat: ").strip()
        no_hp = input("Nomor HP: ").strip()

        if not nama or not alamat or not no_hp:
            print("Semua data harus diisi!")
            return

        anggota = {
            "id": id_anggota,
            "nama": nama,
            "alamat": alamat,
            "no_hp": no_hp
        }

        self.data_anggota.append(anggota)

        print("Anggota berhasil ditambahkan!")

    # ==============================
    # TAMPILKAN ANGGOTA
    # ==============================
    def tampilkan_anggota(self):
        print("\n=== DATA ANGGOTA ===")

        if not self.data_anggota:
            print("Belum ada data anggota.")
            return

        for anggota in self.data_anggota:
            print("----------------------")
            print("ID     :", anggota["id"])
            print("Nama   :", anggota["nama"])
            print("Alamat :", anggota["alamat"])
            print("No HP  :", anggota["no_hp"])

        print("----------------------")
        print("Total anggota:", len(self.data_anggota))

    # ==============================
    # CARI ANGGOTA
    # ==============================
    def cari_anggota(self, id_anggota):
        for anggota in self.data_anggota:
            if anggota["id"] == id_anggota:
                return anggota

        return None

    # ==============================
    # UBAH DATA ANGGOTA
    # ==============================
    def ubah_anggota(self):
        print("\n=== UBAH DATA ANGGOTA ===")

        id_anggota = input("Masukkan ID anggota: ").strip()

        anggota = self.cari_anggota(id_anggota)

        if anggota:
            print("Data anggota ditemukan.")
            print("Kosongkan input jika tidak ingin mengubah data.")

            nama = input("Nama baru: ").strip()
            alamat = input("Alamat baru: ").strip()
            no_hp = input("Nomor HP baru: ").strip()

            if nama:
                anggota["nama"] = nama

            if alamat:
                anggota["alamat"] = alamat

            if no_hp:
                anggota["no_hp"] = no_hp

            print("Data anggota berhasil diperbarui!")

        else:
            print("Anggota tidak ditemukan.")

    # ==============================
    # HAPUS ANGGOTA
    # ==============================
    def hapus_anggota(self):
        print("\n=== HAPUS ANGGOTA ===")

        id_anggota = input("Masukkan ID anggota: ").strip()

        anggota = self.cari_anggota(id_anggota)

        if anggota:
            konfirmasi = input(
                "Yakin ingin menghapus anggota ini? (y/n): "
            ).lower().strip()

            if konfirmasi == "y":
                self.data_anggota.remove(anggota)
                print("Anggota berhasil dihapus!")
            else:
                print("Penghapusan dibatalkan.")

        else:
            print("Anggota tidak ditemukan.")
