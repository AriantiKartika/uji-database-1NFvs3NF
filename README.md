# ⚡ Panduan Uji Kecepatan Normalisasi (1NF vs 3NF)

## 🎯 Tujuan Proyek
Membandingkan performa `UPDATE` dan `SELECT` antara skema database **1NF** (redundansi tinggi) dan **3NF** (redundansi rendah) menggunakan dataset besar.

---

## 1. ⚙️ Pembuatan Data

### Aksi:
Jalankan *script* Python untuk menghasilkan dua set *file* CSV:
* Satu *file* besar untuk skema **1NF** (~10.000 baris).
* Empat *file* terpisah untuk skema **3NF** (~10.000 item total, ~5600 baris Master/Header).

---

## 2. 💾 Implementasi Database

### Aksi:
1.  Buat struktur 5 tabel (4 tabel 3NF, 1 tabel 1NF) di MySQL.
2.  Lakukan pembersihan data (`TRUNCATE`) dengan menonaktifkan pemeriksaan **Foreign Key** sementara.
3.  Impor 5 *file* CSV ke tabel yang sesuai, **wajib** mengikuti urutan relasi (Master ke Transaksi).

---

## 3. ⏱️ Uji Kecepatan & Analisis

### Aksi:
1.  Aktifkan *Profiling* MySQL (`SET profiling = 1`).
2.  Jalankan *query* uji pada Kasus 1 (`UPDATE`) dan Kasus 2 (`SELECT JOIN`).
3.  Catat waktu eksekusi (`SHOW PROFILES;`).

### Kesimpulan:
* **Keunggulan 3NF:** Terlihat pada kecepatan `UPDATE` (modifikasi data master) karena redundansi minim.
* **Keunggulan 1NF:** Mungkin terlihat pada *SELECT* yang kompleks, karena menghindari biaya operasi *JOIN* yang diperlukan oleh 3NF.
