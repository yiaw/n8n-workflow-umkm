<p align="center"><img src="assets/logo.svg" alt="Logo n8n-workflow-umkm" width="96"></p>

# Workflow n8n Contoh untuk UMKM

Kumpulan workflow n8n kecil yang bisa diimpor dan disesuaikan untuk usaha kecil. Semua nama produk, harga, alamat, kontak, dan ID di repo ini adalah contoh placeholder, bukan data usaha atau pelanggan asli.

## Isi repo

| Folder | Workflow | Kegunaan |
| --- | --- | --- |
| `01-chatbot-faq` | Chatbot FAQ Webhook | Menjawab katalog, harga, jam buka, dan alamat dari data contoh |
| `02-pencatatan-order` | Pencatatan Order ke Spreadsheet | Menerima order webhook dan mencatatnya ke Google Sheets |
| `03-pengingat-follow-up` | Pengingat Follow-up Pelanggan | Menyaring pelanggan yang perlu dihubungi setiap hari kerja |

Setiap folder berisi `workflow.json` yang siap diimpor dan `README.md` berisi tujuan, cara impor, bagian yang wajib diganti, dan batasannya.

## Cara memakai

1. Buka n8n Anda dan buat workflow baru.
2. Klik menu titik tiga di kanan atas, pilih **Import from File**.
3. Pilih `workflow.json` dari folder yang Anda inginkan.
4. Baca README di folder tersebut dan ganti semua placeholder sebelum mengaktifkan workflow.
5. Tes dulu dengan data contoh, periksa hasilnya, baru pakai untuk pelanggan asli.

## Peringatan keamanan

Jangan menaruh kredensial di repo ini atau repo publik mana pun. Itu termasuk token API, kata sandi, kunci akses, nomor pelanggan asli, dan ID spreadsheet yang berisi data pelanggan.

Kredensial cukup disimpan di menu Credentials pada n8n Anda. File workflow yang dibagikan hanya boleh berisi placeholder seperti `GANTI_DENGAN_KREDENSIAL_ANDA`. Kalau kredensial asli tidak sengaja terunggah, segera cabut atau ganti kredensial tersebut, karena menghapusnya dari commit terbaru saja tidak cukup.

## Batasan

Workflow ini contoh awal, bukan sistem produksi siap pakai. Sebelum dipakai untuk usaha asli, tambahkan autentikasi webhook, validasi harga dari katalog tepercaya, penanganan error, dan aturan privasi data pelanggan sesuai kebutuhan Anda.

## Lisensi

MIT. Lihat file `LICENSE`.
