class Graph:
    def __init__(self):
        self.graph = {}

    # Menambahkan unit koperasi
    def tambah_unit(self, unit):
        if unit not in self.graph:
            self.graph[unit] = []
            print(f"Unit {unit} berhasil ditambahkan.")
        else:
            print(f"Unit {unit} sudah tersedia.")

    # Menambahkan hubungan antarunit
    def tambah_hubungan(self, unit1, unit2):
        self.tambah_unit(unit1)
        self.tambah_unit(unit2)

        if unit2 not in self.graph[unit1]:
            self.graph[unit1].append(unit2)

        if unit1 not in self.graph[unit2]:
            self.graph[unit2].append(unit1)

        print(f"Hubungan {unit1} dan {unit2} berhasil ditambahkan.")

    # Menampilkan hubungan seluruh unit
    def tampilkan(self):
        print("\n=== HUBUNGAN UNIT KOPERASI ===")

        if not self.graph:
            print("Belum ada unit koperasi.")
            return

        for unit, hubungan in self.graph.items():
            print(f"{unit} -> {hubungan}")

    # Mencari hubungan menggunakan BFS
    def bfs(self, mulai):
        if mulai not in self.graph:
            print("Unit tidak ditemukan.")
            return

        dikunjungi = []
        antrean = [mulai]

        while antrean:
            unit = antrean.pop(0)

            if unit not in dikunjungi:
                dikunjungi.append(unit)

                for tetangga in self.graph[unit]:
                    if tetangga not in dikunjungi:
                        antrean.append(tetangga)

        print("\n=== HASIL BREADTH FIRST SEARCH ===")
        print("Urutan kunjungan:", " -> ".join(dikunjungi))

    # Mencari hubungan menggunakan DFS
    def dfs(self, mulai):
        if mulai not in self.graph:
            print("Unit tidak ditemukan.")
            return

        dikunjungi = []

        def kunjungi(unit):
            dikunjungi.append(unit)

            for tetangga in self.graph[unit]:
                if tetangga not in dikunjungi:
                    kunjungi(tetangga)

        kunjungi(mulai)

        print("\n=== HASIL DEPTH FIRST SEARCH ===")
        print("Urutan kunjungan:", " -> ".join(dikunjungi))

    # Menghapus hubungan antarunit
    def hapus_hubungan(self, unit1, unit2):
        if unit1 not in self.graph or unit2 not in self.graph:
            print("Unit tidak ditemukan.")
            return

        if unit2 in self.graph[unit1]:
            self.graph[unit1].remove(unit2)
            self.graph[unit2].remove(unit1)
            print("Hubungan berhasil dihapus.")
        else:
            print("Hubungan antarunit tidak ditemukan.")

    # Menghitung jumlah unit
    def jumlah_unit(self):
        return len(self.graph)

    # Mengecek apakah Graph kosong
    def is_empty(self):
        return len(self.graph) == 0