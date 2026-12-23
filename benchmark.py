import time
import random

from tree import BST
from hash_table import HashTable


class Benchmark:

    def __init__(self):
        self.ukuran_data = [100, 1000, 5000, 10000]

    # ==========================================
    # PENCARIAN MENGGUNAKAN LIST
    # ==========================================
    def cari_list(self, data, id_anggota):
        for anggota in data:
            if anggota["id"] == id_anggota:
                return anggota
        return None

    # ==========================================
    # PENGUJIAN BENCHMARK
    # ==========================================
    def jalankan_benchmark(self):

        print("\n==============================================")
        print("       BENCHMARK SISTEM KOPERASI")
        print("==============================================")

        print("\nPengujian dilakukan pada:")
        print("- List")
        print("- Binary Search Tree")
        print("- Hash Table")

        print("\nMengukur waktu rata-rata pencarian data...\n")

        print("{:<12} {:<18} {:<18} {:<18}".format(
            "Jumlah Data",
            "List (µs)",
            "BST (µs)",
            "Hash Table (µs)"
        ))

        print("-" * 70)

        for jumlah in self.ukuran_data:

            # Membuat data anggota
            data = []

            for i in range(1, jumlah + 1):
                anggota = {
                    "id": f"A{i:05d}",
                    "nama": f"Anggota {i}",
                    "alamat": f"Alamat {i}",
                    "no_hp": f"08{i:09d}"
                }

                data.append(anggota)

            # Mengacak urutan data agar BST tidak selalu
            # menerima data dalam urutan yang sama
            random.Random(42).shuffle(data)

            # Membuat struktur data
            bst = BST()
            hash_table = HashTable(ukuran=jumlah * 2 + 1)

            # Memasukkan data ke BST dan Hash Table
            for anggota in data:
                bst.tambah(anggota)
                hash_table.tambah(anggota)

            # Membuat daftar ID yang akan dicari
            rng = random.Random(123)
            daftar_id = rng.sample(
                [anggota["id"] for anggota in data],
                min(100, jumlah)
            )

            # ------------------------------
            # BENCHMARK LIST
            # ------------------------------
            mulai = time.perf_counter()

            for id_anggota in daftar_id:
                self.cari_list(data, id_anggota)

            selesai = time.perf_counter()

            waktu_list = (
                (selesai - mulai) / len(daftar_id)
            ) * 1_000_000

            # ------------------------------
            # BENCHMARK BST
            # ------------------------------
            mulai = time.perf_counter()

            for id_anggota in daftar_id:
                bst.cari(id_anggota)

            selesai = time.perf_counter()

            waktu_bst = (
                (selesai - mulai) / len(daftar_id)
            ) * 1_000_000

            # ------------------------------
            # BENCHMARK HASH TABLE
            # ------------------------------
            mulai = time.perf_counter()

            for id_anggota in daftar_id:
                hash_table.cari(id_anggota)

            selesai = time.perf_counter()

            waktu_hash = (
                (selesai - mulai) / len(daftar_id)
            ) * 1_000_000

            # Menampilkan hasil
            print("{:<12} {:<18.4f} {:<18.4f} {:<18.4f}".format(
                jumlah,
                waktu_list,
                waktu_bst,
                waktu_hash
            ))

        print("-" * 70)
        print("\nKeterangan:")
        print("µs = mikrodetik")
        print("Semakin kecil waktu, semakin cepat pencarian.")
        print("\nBenchmark selesai!")

    # ==========================================
    # ANALISIS BIG O
    # ==========================================
    def tampilkan_big_o(self):

        print("\n==============================================")
        print("       ANALISIS BIG O SISTEM KOPERASI")
        print("==============================================")

        data_big_o = [
            ["List", "Pencarian", "O(n)"],
            ["Stack", "Push dan Pop", "O(1)"],
            ["Queue", "Enqueue dan Dequeue", "O(1)"],
            ["Linked List", "Pencarian", "O(n)"],
            ["Binary Search Tree", "Pencarian rata-rata", "O(log n)"],
            ["Hash Table", "Pencarian rata-rata", "O(1)"],
            ["Graph", "BFS dan DFS", "O(V + E)"]
        ]

        print("{:<22} {:<28} {:<15}".format(
            "Struktur Data",
            "Operasi",
            "Big O"
        ))

        print("-" * 70)

        for baris in data_big_o:
            print("{:<22} {:<28} {:<15}".format(
                baris[0],
                baris[1],
                baris[2]
            ))

        print("-" * 70)

        print("\nCatatan:")
        print("1. BST memiliki kompleksitas O(log n) rata-rata.")
        print("2. BST dapat menjadi O(n) pada kondisi terburuk.")
        print("3. Hash Table memiliki O(1) rata-rata.")
        print("4. Hash Table dapat menjadi O(n) pada kondisi terburuk.")
        print("5. Graph menggunakan V (vertex) dan E (edge).")

    # ==========================================
    # MENU ANALISIS
    # ==========================================
    def menu_analisis(self):

        while True:

            print("\n==============================================")
            print("       MENU BIG O DAN BENCHMARK")
            print("==============================================")
            print("1. Analisis Big O")
            print("2. Jalankan Benchmark")
            print("0. Kembali")

            pilihan = input("\nPilih menu: ")

            if pilihan == "1":
                self.tampilkan_big_o()

            elif pilihan == "2":
                self.jalankan_benchmark()

            elif pilihan == "0":
                break

            else:
                print("Pilihan tidak valid!")


# ==========================================
# MENJALANKAN BENCHMARK SECARA TERPISAH
# ==========================================

if __name__ == "__main__":
    benchmark = Benchmark()
    benchmark.menu_analisis()