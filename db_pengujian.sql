-- SQL untuk Skema 1NF (Tabel Tunggal)

CREATE TABLE Pesanan_1NF (
    ID_Pemesanan INT,
    Tgl_Pemesanan DATE,
    ID_Pelanggan INT,
    Nama_Pelanggan VARCHAR(100),
    Alamat_Pelanggan VARCHAR(255),
    ID_Produk INT,
    Nama_Produk VARCHAR(100),
    Harga_Produk DECIMAL(10, 2),
    Jumlah_Beli INT,
    Total_Harga DECIMAL(10, 2),
    -- Kunci gabungan untuk memastikan setiap item pesanan unik
    PRIMARY KEY (ID_Pemesanan, ID_Produk)
);

-- SQL untuk Skema 3NF (Empat Tabel Berelasi)

CREATE TABLE Pelanggan (
    ID_Pelanggan INT PRIMARY KEY,
    Nama_Pelanggan VARCHAR(100),
    Alamat_Pelanggan VARCHAR(255)
);

CREATE TABLE Produk (
    ID_Produk INT PRIMARY KEY,
    Nama_Produk VARCHAR(100),
    Harga_Produk DECIMAL(10, 2)
);

CREATE TABLE Pemesanan (
    ID_Pemesanan INT PRIMARY KEY,
    Tgl_Pemesanan DATE,
    ID_Pelanggan INT,
    -- Menghilangkan data pelanggan yang berulang dari sini
    FOREIGN KEY (ID_Pelanggan) REFERENCES Pelanggan(ID_Pelanggan)
);

CREATE TABLE Detail_Pesanan (
    ID_Pemesanan INT,
    ID_Produk INT,
    Jumlah_Beli INT,
    -- Kunci gabungan
    PRIMARY KEY (ID_Pemesanan, ID_Produk),
    FOREIGN KEY (ID_Pemesanan) REFERENCES Pemesanan(ID_Pemesanan),
    FOREIGN KEY (ID_Produk) REFERENCES Produk(ID_Produk)
);

LOAD DATA INFILE 'D:/sem 5/bdl/normalisasi/tabel_pelanggan_3nf.csv' 
INTO TABLE pelanggan
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS; -- INI PERINTAH UNTUK MELEWATI BARIS HEADER!

LOAD DATA INFILE 'D:/sem 5/bdl/normalisasi/tabel_pelanggan_3nf.csv' 
INTO TABLE pelanggan
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'   -- <--- INI YANG DIGANTI
IGNORE 1 ROWS;

LOAD DATA INFILE 'D:/sem 5/bdl/normalisasi/tabel_produk_3nf.csv' 
INTO TABLE produk
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

LOAD DATA INFILE 'D:/sem 5/bdl/normalisasi/tabel_pemesanan_3nf.csv' 
INTO TABLE pemesanan
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

LOAD DATA INFILE 'D:/sem 5/bdl/normalisasi/tabel_detail_pesanan_3nf.csv' 
INTO TABLE detail_pesanan
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

LOAD DATA INFILE 'D:/sem 5/bdl/normalisasi/tabel_pesanan_1nf.csv' 
INTO TABLE pesanan_1nf
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

SET profiling = 1;

-- Kasus Uji 1: Kecepatan UPDATE (Keuntungan 3NF)
-- 1NF
UPDATE pesanan_1nf SET Alamat_Pelanggan = 'Jl. Baru Hasil Uji 1NF' WHERE ID_Pelanggan = 100;
-- 3NF
UPDATE pelanggan SET Alamat_Pelanggan = 'Jl. Baru Hasil Uji 3NF' WHERE ID_Pelanggan = 100;

-- Kasus Uji 2: Kecepatan SELECT Kompleks (Kelemahan 3NF)
-- 1NF
SELECT Tgl_Pemesanan, Nama_Pelanggan, Nama_Produk, Jumlah_Beli FROM pesanan_1nf WHERE ID_Pemesanan = 200;
-- 3NF
SELECT P.Tgl_Pemesanan, C.Nama_Pelanggan, R.Nama_Produk, D.Jumlah_Beli FROM Pemesanan P JOIN Pelanggan C ON P.ID_Pelanggan = C.ID_Pelanggan JOIN Detail_Pesanan D ON P.ID_Pemesanan = D.ID_Pemesanan JOIN Produk R ON D.ID_Produk = R.ID_Produk WHERE P.ID_Pemesanan = 200;

SHOW PROFILES