# Contoh UMKM: Chatbot FAQ Webhook

Workflow n8n contoh yang menjawab pertanyaan katalog, harga, jam buka, dan alamat dari data contoh. Cocok sebagai titik awal chatbot FAQ toko kecil sebelum disambungkan ke WhatsApp, Telegram, atau widget website.

## Tujuan

- Menerima pesan pelanggan lewat webhook `POST`.
- Menjawab dari katalog contoh di dalam node Code, tanpa layanan AI dan tanpa kredensial.
- Mengembalikan jawaban dalam format JSON: `{ "reply": "...", "pesanMasuk": "...", "contoh": true }`.

## Cara impor ke n8n

1. Buka n8n Anda, buat workflow baru.
2. Klik menu titik tiga di kanan atas, pilih **Import from File**.
3. Pilih file `workflow.json` di folder ini.
4. Klik **Execute Workflow** untuk tes, lalu salin URL webhook tes dari node **Webhook Pesan Masuk**.
5. Kirim permintaan contoh, misalnya dengan curl:

   ```bash
   curl -X POST "URL_WEBHOOK_ANDA" \
     -H "Content-Type: application/json" \
     -d '{"message": "harga kopi berapa?"}'
   ```

6. Kalau jawaban sudah benar, aktifkan workflow dan pakai URL webhook produksi.

## Yang wajib diganti

- Katalog, harga, jam buka, dan alamat contoh di node **Jawab dari Katalog Contoh**. Semua data di file ini contoh, bukan data usaha asli.
- Path webhook `contoh-chatbot-faq` boleh diganti supaya tidak mudah ditebak.
- Sambungan ke kanal chat Anda. Workflow ini baru menjawab webhook, belum mengirim ke WhatsApp atau Telegram.

## Batasan

- Pencocokan kata kunci masih sederhana. Pertanyaan di luar katalog, harga, jam buka, dan alamat akan dijawab pesan cadangan.
- Belum ada ingatan percakapan, stok, ongkir, atau pembayaran.
- Webhook publik bisa dipanggil siapa saja yang tahu URL-nya. Untuk produksi, pertimbangkan autentikasi webhook atau pembatasan dari kanal chat Anda.
- Jangan menaruh token atau kredensial asli di file workflow yang dibagikan ke repo publik.
