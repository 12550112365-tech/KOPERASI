class Stack:
    def __init__(self):
        self.data = []

    def push(self, transaksi):
        self.data.append(transaksi)

    def pop(self):
        if self.is_empty():
            print("Riwayat koreksi kosong.")
            return None

        return self.data.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.data[-1]

    def is_empty(self):
        return len(self.data) == 0

    def tampilkan(self):
        print("\n=== RIWAYAT KOREKSI ===")

        if self.is_empty():
            print("Belum ada riwayat koreksi.")
            return

        for transaksi in reversed(self.data):
            print(transaksi)