# KOPERASI
Memenuhi project uas struktur data
# Sistem Koperasi Simpan Pinjam

## Deskripsi Proyek

Sistem Koperasi Simpan Pinjam merupakan program sederhana berbasis Python yang dibuat untuk memenuhi tugas Project Akhir mata kuliah Struktur Data.

Program ini dirancang untuk membantu pengelolaan data anggota, transaksi simpanan, pengajuan pinjaman, riwayat aktivitas, serta hubungan antarunit dalam koperasi.

Proyek ini menerapkan konsep **Data Structure** dan **Object-Oriented Programming (OOP)** dengan membagi program ke dalam beberapa modul Python agar lebih terstruktur dan mudah dikembangkan.

## Tujuan

1. Menerapkan konsep struktur data menggunakan bahasa pemrograman Python.
2. Membuat sistem sederhana untuk pengelolaan koperasi simpan pinjam.
3. Memahami penggunaan berbagai struktur data dalam program.
4. Mengintegrasikan beberapa struktur data ke dalam satu aplikasi.
5. Melakukan analisis kompleksitas algoritma menggunakan Big O dan Benchmark.

## Teknologi yang Digunakan

- Bahasa Pemrograman: Python
- Versi Python: Python 3.11
- Code Editor: Visual Studio Code
- Platform: Terminal / Command Prompt
- Version Control: Git dan GitHub

## Struktur Data yang Digunakan

| Struktur Data | Penerapan dalam Program |
|---|---|
| List | Menyimpan data anggota, simpanan, dan pinjaman. |
| Stack | Menyimpan riwayat perubahan status pinjaman. |
| Queue | Mengatur antrean pengajuan pinjaman menggunakan prinsip FIFO. |
| Linked List | Menyimpan riwayat pengajuan dan perubahan status pinjaman. |
| Binary Search Tree (BST) | Membantu pencarian data anggota berdasarkan ID. |
| Hash Table | Membantu pencarian data anggota berdasarkan ID menggunakan fungsi hash. |
| Graph | Menggambarkan hubungan antarunit dalam koperasi. |

## Fitur Program

### 1. Manajemen Anggota
- Menambahkan data anggota.
- Menampilkan data anggota.
- Mengubah data anggota.
- Menghapus data anggota.
- Mencari anggota menggunakan BST.
- Mencari anggota menggunakan Hash Table.
- Menampilkan struktur Tree dan Hash Table.

### 2. Manajemen Simpanan
- Melakukan penyetoran simpanan.
- Melakukan penarikan simpanan.
- Menampilkan riwayat simpanan.

### 3. Manajemen Pinjaman
- Mengajukan pinjaman.
- Menampilkan data pinjaman.
- Mengubah status pinjaman.
- Melihat riwayat koreksi menggunakan Stack.
- Melihat antrean pinjaman menggunakan Queue.
- Mengambil antrean pinjaman berikutnya.

### 4. Manajemen Linked List
- Menampilkan riwayat aktivitas.
- Mencari riwayat berdasarkan kata kunci.
- Menghitung jumlah riwayat.
- Menghapus seluruh riwayat.

### 5. Manajemen Graph
- Menambahkan unit koperasi.
- Menambahkan hubungan antarunit.
- Menampilkan hubungan antarunit.
- Melakukan pencarian menggunakan BFS.
- Melakukan pencarian menggunakan DFS.
- Menghapus hubungan antarunit.

### 6. Analisis Big O dan Benchmark

Analisis Big O dan Benchmark dijalankan secara terpisah melalui file `benchmark.py`.

Pengujian Benchmark membandingkan kecepatan pencarian data menggunakan:
- List.
- Binary Search Tree.
- Hash Table.

Pengujian dilakukan dengan variasi jumlah data:
- 100 data.
- 1.000 data.
- 5.000 data.
- 10.000 data.

Hasil pengujian ditampilkan dalam bentuk tabel waktu rata-rata pencarian dengan satuan mikrodetik (µs).

## Struktur Folder

```text
koperasi_simpan_pinjam/
│
├── anggota.py
├── simpanan.py
├── pinjaman.py
├── stack.py
├── queue.py
├── linkedlist.py
├── tree.py
├── graph.py
├── hash_table.py
├── benchmark.py
└── main.py
```

## Cara Menjalankan Program

### 1. Persyaratan

Pastikan Python 3.11 atau versi yang kompatibel telah terpasang di komputer.

### 2. Clone Repository

```bash
git clone URL_REPOSITORY_KALIAN
```

Ganti `URL_REPOSITORY_KALIAN` dengan alamat repository GitHub proyek.

### 3. Masuk ke Folder Proyek

```bash
cd koperasi_simpan_pinjam
```

### 4. Menjalankan Program Utama

```bash
python main.py
```

Program akan menampilkan menu utama Sistem Koperasi Simpan Pinjam.

### 5. Menjalankan Analisis Big O dan Benchmark

Untuk menjalankan analisis Big O dan Benchmark secara terpisah, gunakan perintah:

```bash
python benchmark.py
```

Kemudian pilih menu analisis yang tersedia.

## Analisis Kompleksitas Big O

Berikut perkiraan kompleksitas waktu operasi pada struktur data yang digunakan:

| Struktur Data | Operasi | Kompleksitas |
|---|---|---|
| List | Pencarian | O(n) |
| Stack | Push dan Pop | O(1) |
| Queue | Enqueue dan Dequeue | O(1) |
| Linked List | Pencarian | O(n) |
| Binary Search Tree | Pencarian rata-rata | O(log n) |
| Hash Table | Pencarian rata-rata | O(1) |
| Graph | BFS dan DFS | O(V + E) |

Keterangan:
- `n` = jumlah data.
- `V` = jumlah vertex atau simpul.
- `E` = jumlah edge atau hubungan.
- Kompleksitas BST dapat menjadi O(n) pada kondisi terburuk.
- Kompleksitas Hash Table dapat menjadi O(n) pada kondisi terburuk.

## Anggota Kelompok

**Kelompok 5**

| No. | Nama | NIM |
|---|---|---|
| 1 | Muslim Abdul Aziz | 12550112365 |
| 2 | M. Vicky Hardiyansyah | 12550112268 |
| 3 | Taqwim Alamsyah | 12550112392 |

## Dosen Pengampu

Lola Oktavia, S.S.T, M.Sc.

## Program Studi

Teknik Informatika  
Fakultas Sains dan Teknologi  
Universitas Islam Negeri Sultan Syarif Kasim Riau  
2026

---

**Catatan:** Program ini merupakan proyek pembelajaran untuk menerapkan konsep Struktur Data dan OOP menggunakan Python. Data program disimpan selama program berjalan dan belum menggunakan database permanen.
