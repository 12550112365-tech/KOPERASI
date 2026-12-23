class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.jumlah_data = 0

    # Menambahkan anggota
    def tambah(self, data):
        if self.cari(data["id"]) is not None:
            print("ID anggota sudah terdaftar di Tree.")
            return

        self.root = self._tambah(self.root, data)
        self.jumlah_data += 1

    def _tambah(self, node, data):
        if node is None:
            return Node(data)

        if data["id"] < node.data["id"]:
            node.left = self._tambah(node.left, data)

        elif data["id"] > node.data["id"]:
            node.right = self._tambah(node.right, data)

        return node

    # Mencari anggota
    def cari(self, id_anggota):
        sekarang = self.root

        while sekarang:
            if id_anggota == sekarang.data["id"]:
                return sekarang.data

            elif id_anggota < sekarang.data["id"]:
                sekarang = sekarang.left

            else:
                sekarang = sekarang.right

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

    # Inorder
    def inorder(self, node=None):
        if node is None:
            node = self.root

        if node:
            if node.left:
                self.inorder(node.left)

            print(node.data)

            if node.right:
                self.inorder(node.right)

    # Preorder
    def preorder(self, node=None):
        if node is None:
            node = self.root

        if node:
            print(node.data)

            if node.left:
                self.preorder(node.left)

            if node.right:
                self.preorder(node.right)

    # Postorder
    def postorder(self, node=None):
        if node is None:
            node = self.root

        if node:
            if node.left:
                self.postorder(node.left)

            if node.right:
                self.postorder(node.right)

            print(node.data)

    # Menampilkan seluruh anggota
    def tampilkan(self):
        print("\n=== DATA ANGGOTA TREE (INORDER) ===")

        if self.is_empty():
            print("Tree masih kosong.")
            return

        self.inorder()

    # Mengecek Tree kosong
    def is_empty(self):
        return self.root is None

    # Menghitung data
    def ukuran(self):
        return self.jumlah_data