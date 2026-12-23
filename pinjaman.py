class Pinjaman:
    def __init__(self):
        self.data_pinjaman = []

    # ==============================
    # PENGAJUAN PINJAMAN
    # ==============================
    def ajukan_pinjaman(self, anggota, queue, riwayat):
        print("\n=== PENGAJUAN PINJAMAN ===")

        id_anggota = input("ID Anggota: ")

        data = anggota.cari_anggota(id_anggota)

        if not data:
            print("Anggota tidak ditemukan.")
            return

        try:
            jumlah = int(input("Jumlah pinjaman: Rp"))

            if jumlah <= 0:
                print("Jumlah pinjaman harus lebih dari 0.")
                return

            pinjaman = {
                "id_pinjaman": "P" + str(len(self.data_pinjaman) + 1).zfill(3),
                "id_anggota": id_anggota,
                "nama": data["nama"],
                "jumlah": jumlah,
                "status": "Menunggu"
            }

            # Menyimpan ke List
            self.data_pinjaman.append(pinjaman)

            # Memasukkan ke Queue
            queue.enqueue(pinjaman)

            # Mencatat ke Linked List
            riwayat.tambah({
                "aktivitas": "Pengajuan Pinjaman",
                "id_pinjaman": pinjaman["id_pinjaman"],
                "nama": pinjaman["nama"],
                "jumlah": jumlah,
                "status": "Menunggu"
            })

            print("\nPengajuan pinjaman berhasil!")
            print("ID Pinjaman:", pinjaman["id_pinjaman"])
            print("Status:", pinjaman["status"])

        except ValueError:
            print("Masukkan jumlah dalam angka.")

    # ==============================
    # TAMPILKAN PINJAMAN
    # ==============================
    def tampilkan_pinjaman(self):
        print("\n=== DATA PINJAMAN ===")

        if not self.data_pinjaman:
            print("Belum ada pengajuan pinjaman.")
            return

        for pinjaman in self.data_pinjaman:
            print("----------------------")
            print("ID Pinjaman :", pinjaman["id_pinjaman"])
            print("ID Anggota  :", pinjaman["id_anggota"])
            print("Nama        :", pinjaman["nama"])
            print("Jumlah      : Rp", pinjaman["jumlah"])
            print("Status      :", pinjaman["status"])

    # ==============================
    # UBAH STATUS + STACK
    # ==============================
    def ubah_status(self, stack, riwayat):
        print("\n=== UBAH STATUS PINJAMAN ===")

        id_pinjaman = input("Masukkan ID Pinjaman: ")

        for pinjaman in self.data_pinjaman:

            if pinjaman["id_pinjaman"] == id_pinjaman:

                print("Status saat ini:", pinjaman["status"])
                print("1. Disetujui")
                print("2. Ditolak")

                pilihan = input("Pilih status: ")

                status_lama = pinjaman["status"]

                if pilihan == "1":
                    status_baru = "Disetujui"

                elif pilihan == "2":
                    status_baru = "Ditolak"

                else:
                    print("Pilihan tidak valid.")
                    return

                if status_lama == status_baru:
                    print("Status pinjaman tidak berubah.")
                    return

                # Menyimpan riwayat ke Stack
                stack.push({
                    "id_pinjaman": id_pinjaman,
                    "nama": pinjaman["nama"],
                    "status_lama": status_lama,
                    "status_baru": status_baru
                })

                # Memperbarui status
                pinjaman["status"] = status_baru

                # Mencatat ke Linked List
                riwayat.tambah({
                    "aktivitas": "Perubahan Status Pinjaman",
                    "id_pinjaman": id_pinjaman,
                    "nama": pinjaman["nama"],
                    "status_lama": status_lama,
                    "status_baru": status_baru
                })

                print("\nStatus pinjaman berhasil diubah!")
                print("Status lama:", status_lama)
                print("Status baru:", status_baru)

                return

        print("Data pinjaman tidak ditemukan.")