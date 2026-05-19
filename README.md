# # Supermarket Sales Dashboard 📊

Aplikasi dashboard analitik berbasis desktop yang dibangun menggunakan Python, PySide6, Pandas, dan Matplotlib. 

## Sumber Dataset (Kaggle)
Dataset yang digunakan dalam proyek ini adalah **Supermarket Sales Dataset** yang diambil dari platform Kaggle:
🔗 **Link Dataset**: [https://www.kaggle.com/datasets/faresashraf1001/supermarket-sales](https://www.kaggle.com/datasets/faresashraf1001/supermarket-sales)

## Penjelasan Singkat Isi Dataset
Dataset ini merekam data historis penjualan supermarket selama 3 bulan pada 3 cabang berbeda. Total terdapat 1000 baris data transaksi. Analisis pada dashboard ini memanfaatkan beberapa kolom utama berikut:

* **Invoice ID**: Nomor faktur unik untuk setiap transaksi (Identitas transaksi).
* **Branch**: Cabang supermarket (A, B, atau C). Digunakan sebagai filter utama pada dashboard untuk melihat performa per cabang.
* **Product line**: Kategori produk yang dibeli (misal: *Electronic accessories, Fashion accessories, Food and beverages*). Digunakan untuk visualisasi *Bar Chart* total penjualan.
* **Sales**: Sales harga belanjaan termasuk pajak. Digunakan untuk menghitung agregasi pendapatan.
* **Payment**: Metode pembayaran yang digunakan pelanggan (*Cash, Credit card, Ewallet*). Divisualisasikan menggunakan *Pie Chart* untuk melihat persentase preferensi pembayaran.
* **Rating**: Penilaian pelanggan (skala 1-10) terhadap pengalaman belanjanya.

## Fitur Aplikasi
1. **Interactive Filter**: Memfilter seluruh data dan visualisasi berdasarkan Cabang (Branch).
2. **Data Table**: Menampilkan 100 data mentah transaksi (*read-only*) menggunakan `QTableWidget`.
3. **Data Aggregation**: Menggunakan Pandas untuk mengelompokkan data (Total Penjualan per Kategori Produk & Distribusi Metode Pembayaran).
4. **Export Chart**: Menyimpan visualisasi chart (Bar & Pie) secara langsung ke dalam format `.png`.
5. **Responsive UI**: Layout akan menyesuaikan ukuran secara otomatis saat jendela di-resize (menggunakan `QSizePolicy`).