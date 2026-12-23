from anggota import Anggota
from simpanan import Simpanan
from pinjaman import Pinjaman

from stack import Stack
from queue import Queue
from linkedlist import LinkedList
from tree import BST
from graph import Graph
from hash_table import HashTable


# ==================================
# MEMBUAT OBJEK
# ==================================

anggota = Anggota()
simpanan = Simpanan()
pinjaman = Pinjaman()

stack = Stack()
queue = Queue()
riwayat = LinkedList()

tree = BST()
hash_table = HashTable()
graph = Graph()


# ==================================
# SINKRONISASI TREE DAN HASH TABLE
# ==================================

def sinkronisasi_index():
    global tree, hash_table

    # Membuat ulang Tree
    tree = BST()

    # Membuat ulang Hash Table
    hash_table = HashTable()

    # Memasukkan seluruh anggota dari List
    for data in anggota.data_anggota:
        tree.tambah(data)
        hash_table.tambah(data)


# ==================================
# MENU ANGGOTA
# ==================================

def menu_anggota():
    while True:
        print("\n=== MENU ANGGOTA ===")
        print("1. Tambah Anggota")
        print("2. Tampilkan Anggota")
        print("3. Ubah Anggota")
        print("4. Hapus Anggota")
        print("5. Cari Anggota (Tree)")
        print("6. Cari Anggota (Hash Table)")
        print("7. Tampilkan Data Tree")
        print("8. Tampilkan Hash Table")
        print("0. Kembali")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            anggota.tambah_anggota()
            sinkronisasi_index()

        elif pilihan == "2":
            anggota.tampilkan_anggota()

        elif pilihan == "3":
            anggota.ubah_anggota()
            sinkronisasi_index()

        elif pilihan == "4":
            anggota.hapus_anggota()
            sinkronisasi_index()

        elif pilihan == "5":
            id_anggota = input("Masukkan ID anggota: ")
            tree.tampilkan_pencarian(id_anggota)

        elif pilihan == "6":
            id_anggota = input("Masukkan ID anggota: ")
            hash_table.tampilkan_pencarian(id_anggota)

        elif pilihan == "7":
            tree.tampilkan()

        elif pilihan == "8":
            hash_table.tampilkan()

        elif pilihan == "0":
            break

        else:
            print("Pilihan tidak valid.")


# ==================================
# MENU SIMPANAN
# ==================================

def menu_simpanan():
    while True:
        print("\n=== MENU SIMPANAN ===")
        print("1. Setor Simpanan")
        print("2. Tarik Simpanan")
        print("3. Riwayat Simpanan")
        print("0. Kembali")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            simpanan.setor_simpanan(anggota)

        elif pilihan == "2":
            simpanan.tarik_simpanan(anggota)

        elif pilihan == "3":
            simpanan.tampilkan_simpanan()

        elif pilihan == "0":
            break

        else:
            print("Pilihan tidak valid.")


# ==================================
# MENU PINJAMAN
# ==================================

def menu_pinjaman():
    while True:
        print("\n=== MENU PINJAMAN ===")
        print("1. Ajukan Pinjaman")
        print("2. Tampilkan Pinjaman")
        print("3. Ubah Status Pinjaman")
        print("4. Riwayat Koreksi (Stack)")
        print("5. Lihat Antrean Pinjaman (Queue)")
        print("6. Ambil Antrean Berikutnya")
        print("0. Kembali")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            pinjaman.ajukan_pinjaman(
                anggota,
                queue,
                riwayat
            )

        elif pilihan == "2":
            pinjaman.tampilkan_pinjaman()

        elif pilihan == "3":
            pinjaman.ubah_status(
                stack,
                riwayat
            )

        elif pilihan == "4":
            stack.tampilkan()

        elif pilihan == "5":
            queue.tampilkan()

        elif pilihan == "6":
            data = queue.dequeue()

            if data:
                print("\n=== DATA ANTREAN DIAMBIL ===")
                print("ID Pinjaman :", data["id_pinjaman"])
                print("Nama        :", data["nama"])
                print("Jumlah      : Rp", data["jumlah"])
                print("Status      :", data["status"])

                print("\nCatatan: Status pinjaman masih Menunggu.")
                print("Gunakan menu Ubah Status Pinjaman untuk memproses keputusan.")

        elif pilihan == "0":
            break

        else:
            print("Pilihan tidak valid.")


# ==================================
# MENU LINKED LIST
# ==================================

def menu_linkedlist():
    while True:
        print("\n=== MENU LINKED LIST ===")
        print("1. Tampilkan Riwayat")
        print("2. Cari Riwayat")
        print("3. Jumlah Riwayat")
        print("4. Hapus Semua Riwayat")
        print("0. Kembali")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            riwayat.tampilkan()

        elif pilihan == "2":
            kata = input("Masukkan kata kunci: ")
            riwayat.cari(kata)

        elif pilihan == "3":
            print("Jumlah riwayat:", riwayat.ukuran())

        elif pilihan == "4":
            konfirmasi = input(
                "Yakin menghapus semua riwayat? (y/n): "
            )

            if konfirmasi.lower() == "y":
                riwayat.hapus_semua()

        elif pilihan == "0":
            break

        else:
            print("Pilihan tidak valid.")


# ==================================
# MENU GRAPH
# ==================================

def menu_graph():
    while True:
        print("\n=== MENU GRAPH ===")
        print("1. Tambah Unit")
        print("2. Tambah Hubungan")
        print("3. Tampilkan Hubungan")
        print("4. BFS")
        print("5. DFS")
        print("6. Hapus Hubungan")
        print("0. Kembali")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            unit = input("Nama unit: ")
            graph.tambah_unit(unit)

        elif pilihan == "2":
            unit1 = input("Unit pertama: ")
            unit2 = input("Unit kedua: ")

            graph.tambah_hubungan(unit1, unit2)

        elif pilihan == "3":
            graph.tampilkan()

        elif pilihan == "4":
            mulai = input("Mulai dari unit: ")
            graph.bfs(mulai)

        elif pilihan == "5":
            mulai = input("Mulai dari unit: ")
            graph.dfs(mulai)

        elif pilihan == "6":
            unit1 = input("Unit pertama: ")
            unit2 = input("Unit kedua: ")

            graph.hapus_hubungan(unit1, unit2)

        elif pilihan == "0":
            break

        else:
            print("Pilihan tidak valid.")


# ==================================
# PROGRAM UTAMA
# ==================================

while True:
    print("\n================================")
    print("   SISTEM KOPERASI SIMPAN PINJAM")
    print("================================")

    print("1. Manajemen Anggota")
    print("2. Manajemen Simpanan")
    print("3. Manajemen Pinjaman")
    print("4. Riwayat Transaksi (Linked List)")
    print("5. Hubungan Unit Koperasi (Graph)")
    print("0. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        menu_anggota()

    elif pilihan == "2":
        menu_simpanan()

    elif pilihan == "3":
        menu_pinjaman()

    elif pilihan == "4":
        menu_linkedlist()

    elif pilihan == "5":
        menu_graph()

    elif pilihan == "0":
        print("\nTerima kasih telah menggunakan program.")
        break

    else:
        print("Pilihan tidak valid.")