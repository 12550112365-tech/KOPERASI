class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.jumlah_data = 0

    # Menambahkan data ke akhir Linked List
    def tambah(self, data):
        node_baru = Node(data)

        if self.head is None:
            self.head = node_baru

        else:
            sekarang = self.head

            while sekarang.next:
                sekarang = sekarang.next

            sekarang.next = node_baru

        self.jumlah_data += 1
        print("Riwayat transaksi berhasil ditambahkan.")

    # Menampilkan seluruh riwayat
    def tampilkan(self):
        print("\n=== RIWAYAT TRANSAKSI ===")

        if self.head is None:
            print("Belum ada transaksi.")
            return

        sekarang = self.head
        nomor = 1

        while sekarang:
            print(f"{nomor}. {sekarang.data}")

            sekarang = sekarang.next
            nomor += 1

    # Mengecek apakah kosong
    def is_empty(self):
        return self.head is None

    # Menghitung jumlah data
    def ukuran(self):
        return self.jumlah_data

    # Mencari riwayat
    def cari(self, kata_kunci):
        sekarang = self.head
        nomor = 1
        ditemukan = False

        while sekarang:
            if kata_kunci.lower() in str(sekarang.data).lower():
                print(f"{nomor}. {sekarang.data}")
                ditemukan = True

            sekarang = sekarang.next
            nomor += 1

        if not ditemukan:
            print("Transaksi tidak ditemukan.")

    # Menghapus semua riwayat
    def hapus_semua(self):
        self.head = None
        self.jumlah_data = 0

        print("Seluruh riwayat berhasil dihapus.")