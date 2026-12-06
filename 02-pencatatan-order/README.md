# Contoh UMKM: Pencatatan Order ke Spreadsheet

Workflow n8n contoh yang menerima order lewat webhook, memvalidasi isinya, menghitung total, lalu mencatatnya sebagai baris baru di Google Sheets.

## Tujuan

- Menerima order dari formulir, website, atau chatbot lewat webhook `POST`.
- Memastikan nama, produk, dan jumlah terisi sebelum dicatat.
- Menyimpan waktu, nama, produk, jumlah, harga satuan, total, catatan, dan status `BARU` ke spreadsheet.

## Cara impor ke n8n

1. Siapkan Google Sheets dengan sheet bernama `Order` dan baris judul persis: `waktu`, `nama`, `produk`, `jumlah`, `hargaSatuan`, `total`, `catatan`, `status`.
2. Buka n8n Anda, buat workflow baru.
3. Klik menu titik tiga di kanan atas, pilih **Import from File**.
4. Pilih file `workflow.json` di folder ini.
5. Buka node **Catat ke Google Sheets (GANTI KREDENSIAL)**, pilih kredensial Google Sheets milik Anda, lalu pilih spreadsheet dan sheet `Order`.
6. Tes dengan **Execute Workflow**, lalu kirim order contoh:

   ```bash
   curl -X POST "URL_WEBHOOK_ANDA" \
     -H "Content-Type: application/json" \
     -d '{"nama":"Pelanggan Contoh","produk":"Kopi Susu Contoh","jumlah":2,"hargaSatuan":15000,"catatan":"Tanpa gula"}'
   ```

7. Periksa baris baru di spreadsheet. Kalau sudah benar, aktifkan workflow.

## Yang wajib diganti

- Kredensial placeholder `GANTI_DENGAN_KREDENSIAL_ANDA` di node Google Sheets. Pilih atau buat kredensial Anda sendiri di n8n.
- ID spreadsheet placeholder `GANTI_DENGAN_ID_SPREADSHEET_ANDA`. Pilih spreadsheet Anda dari daftar di node tersebut.
- Nama sheet dan nama kolom bila spreadsheet Anda berbeda.
- Path webhook `contoh-order-masuk` boleh diganti supaya tidak mudah ditebak.

## Batasan

- Harga satuan masih dikirim dari pemanggil webhook. Untuk produksi, ambil harga dari katalog tepercaya di server supaya pembeli tidak bisa mengubah harga.
- Belum ada cek stok, pembayaran, ongkir, atau notifikasi ke admin.
- Webhook publik bisa dipanggil siapa saja yang tahu URL-nya. Untuk produksi, tambahkan autentikasi dan validasi tambahan.
- Jangan pernah menaruh kredensial, token, atau ID spreadsheet asli di repo publik. Kredensial cukup disimpan di n8n Anda.
