import pandas as pd
import numpy as np

# --- 1. Master Data (500 Pelanggan & 100 Produk) ---
print("--- 1. Membuat Data Master ---")

N_PELANGGAN = 500
N_PRODUK = 100
N_PESANAN_BASE = 5000 # Target 5000 entitas pesanan

# A. Master Pelanggan (500 Baris)
pelanggan_data = {
    'ID_Pelanggan': np.arange(1, N_PELANGGAN + 1),
    'Nama_Pelanggan': [f'Pelanggan {i}' for i in range(1, N_PELANGGAN + 1)],
    # Buat Alamat acak
    'Alamat_Pelanggan': [f'Jalan {i}, Kota XYZ' for i in np.random.randint(1, 1000, N_PELANGGAN)]
}
df_pelanggan = pd.DataFrame(pelanggan_data)
df_pelanggan.to_csv('tabel_pelanggan_3nf.csv', index=False)
print(f"-> Master Pelanggan: {len(df_pelanggan)} baris (tabel_pelanggan_3nf.csv)")

# B. Master Produk (100 Baris)
produk_data = {
    'ID_Produk': np.arange(1, N_PRODUK + 1),
    'Nama_Produk': [f'Produk A-{i}' if i % 2 == 0 else f'Produk B-{i}' for i in range(1, N_PRODUK + 1)],
    # Harga produk acak antara 10,000 sampai 500,000
    'Harga_Produk': np.round(np.random.uniform(10000, 500000, N_PRODUK), 0)
}
df_produk = pd.DataFrame(produk_data)
df_produk.to_csv('tabel_produk_3nf.csv', index=False)
print(f"-> Master Produk: {len(df_produk)} baris (tabel_produk_3nf.csv)")

# --- 2. Membuat Tabel 1NF (Simulasi Redundansi) ---
print("\n--- 2. Membuat Tabel 1NF (~10.000 Baris) ---")

pesanan_base = []

# Loop untuk 5000 pesanan unik
for i in range(1, N_PESANAN_BASE + 1):
    id_pesanan = i
    
    # --- Data Pelanggan (Akan Berulang di 1NF) ---
    # Pilih pelanggan acak dari 500 yang sudah ada
    pelanggan_idx = np.random.randint(0, N_PELANGGAN)
    pelanggan_row = df_pelanggan.iloc[pelanggan_idx]
    
    tgl_pemesanan = pd.to_datetime('2024-01-01') + pd.to_timedelta(np.random.randint(0, 365), unit='D')
    
    # Tentukan jumlah item (1 sampai 5 item per pesanan)
    n_item = np.random.randint(1, 6)
    
    # Pilih ID Produk acak dan unik sebanyak n_item
    produk_terpilih = np.random.choice(df_produk['ID_Produk'], n_item, replace=False)
    
    # --- Masukkan Item Produk ke Dalam Pesanan ---
    for id_prod in produk_terpilih:
        produk_info = df_produk[df_produk['ID_Produk'] == id_prod].iloc[0]
        
        jumlah_beli = np.random.randint(1, 10)
        harga_produk = produk_info['Harga_Produk']
        
        pesanan_base.append({
            'ID_Pemesanan': id_pesanan,
            'Tgl_Pemesanan': tgl_pemesanan.strftime('%Y-%m-%d'),
            
            # Data Pelanggan (REDUNDAN)
            'ID_Pelanggan': pelanggan_row['ID_Pelanggan'], 
            'Nama_Pelanggan': pelanggan_row['Nama_Pelanggan'], 
            'Alamat_Pelanggan': pelanggan_row['Alamat_Pelanggan'],
            
            # Data Produk (REDUNDAN)
            'ID_Produk': id_prod,
            'Nama_Produk': produk_info['Nama_Produk'],
            'Harga_Produk': harga_produk,
            
            # Detail Transaksi
            'Jumlah_Beli': jumlah_beli,
            'Total_Harga': jumlah_beli * harga_produk
        })

df_1nf = pd.DataFrame(pesanan_base)
df_1nf.to_csv('tabel_pesanan_1nf.csv', index=False)

print(f"-> Tabel 1NF berhasil dibuat: {len(df_1nf)} baris (tabel_pesanan_1nf.csv)")


# --- 3. Memecah Data Menjadi 3NF ---
print("\n--- 3. Memecah Data Menjadi Struktur 3NF ---")

# A. Tabel Pemesanan (Header Pesanan)
# Ambil data pemesanan unik dari 1NF
df_pemesanan = df_1nf[['ID_Pemesanan', 'Tgl_Pemesanan', 'ID_Pelanggan']].drop_duplicates().reset_index(drop=True)
df_pemesanan.to_csv('tabel_pemesanan_3nf.csv', index=False)
print(f"-> Pemesanan (Header): {len(df_pemesanan)} baris (tabel_pemesanan_3nf.csv)")

# B. Tabel Detail Pesanan (Item Pesanan)
# Ambil detail transaksi (item)
df_detail_pesanan = df_1nf[['ID_Pemesanan', 'ID_Produk', 'Jumlah_Beli']].copy()
df_detail_pesanan.to_csv('tabel_detail_pesanan_3nf.csv', index=False)
print(f"-> Detail Pesanan: {len(df_detail_pesanan)} baris (tabel_detail_pesanan_3nf.csv)")

print("\n✅ Semua file data sudah siap dalam format CSV.")
print("Langkah selanjutnya: Impor semua file CSV ke database Anda dan lakukan Uji Kecepatan.")