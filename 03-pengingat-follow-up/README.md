# Contoh UMKM: Pengingat Follow-up Pelanggan

Workflow n8n contoh yang setiap hari kerja pukul 09.00 WIB membaca daftar pelanggan dari Google Sheets, menyaring yang perlu di-follow-up, lalu menyiapkan teks pesannya.

## Tujuan

- Mengingatkan admin tentang pelanggan yang tanggal follow-up-nya hari ini atau sudah lewat.
- Melewati pelanggan yang statusnya sudah `SELESAI`.
- Menyiapkan pesan sapaan yang bisa dikirim lewat kanal pilihan Anda.

## Cara impor ke n8n

1. Siapkan Google Sheets dengan sheet bernama `Pelanggan` dan baris judul: `nama`, `kontak`, `tanggalFollowUp`, `statusFollowUp`. Tanggal memakai format `YYYY-MM-DD`.
2. Buka n8n Anda, buat workflow baru.
3. Klik menu titik tiga di kanan atas, pilih **Import from File**.
4. Pilih file `workflow.json` di folder ini.
5. Buka node **Baca Daftar Pelanggan (GANTI KREDENSIAL)**, pilih kredensial Google Sheets milik Anda, lalu pilih spreadsheet dan sheet `Pelanggan`.
6. Klik **Execute Workflow** dan periksa hasil node **Saring yang Perlu Di-follow-up**.
7. Ganti node pengiriman, tes sekali lagi, baru aktifkan workflow.

## Yang wajib diganti

- Kredensial placeholder `GANTI_DENGAN_KREDENSIAL_ANDA` di node Google Sheets. Pilih atau buat kredensial Anda sendiri di n8n.
- ID spreadsheet placeholder `GANTI_DENGAN_ID_SPREADSHEET_ANDA`. Pilih spreadsheet Anda dari daftar di node tersebut.
- Node **Kirim Pesan (NONAKTIF - GANTI DULU)**. Node ini sengaja nonaktif dan mengarah ke `https://contoh.invalid/kirim-pesan` supaya tidak ada pesan terkirim ke alamat yang salah. Ganti dengan node WhatsApp, Telegram, email, atau HTTP Request milik Anda, lalu aktifkan node tersebut.
- Isi pesan, jam jadwal, dan zona waktu bila kebutuhan Anda berbeda. Jadwal bawaan contoh: Senin sampai Jumat pukul 09.00 `Asia/Jakarta`.

## Batasan

- Workflow ini tidak mengubah status pelanggan setelah pesan terkirim. Admin perlu menandai `SELESAI` sendiri, atau tambahkan node pembaruan spreadsheet.
- Kontak pelanggan adalah data pribadi. Simpan hanya yang memang diperlukan dan jangan membagikan spreadsheet pelanggan ke publik.
- Pengiriman massal bisa melanggar aturan kanal chat dan mengganggu pelanggan. Kirim hanya ke pelanggan yang memang bersedia dihubungi.
- Jangan pernah menaruh kredensial, token, nomor pelanggan asli, atau ID spreadsheet asli di repo publik.
