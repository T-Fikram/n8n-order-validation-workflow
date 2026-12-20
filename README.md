# n8n Automated Order Validation & Sync Workflow

## Problem
Memeriksa, mencatat, dan meneruskan data pesanan masuk secara manual membuang banyak waktu karena pekerjaannya terus berulang. Selain itu, jika ada pesanan dengan data yang tidak lengkap (misalnya nama kosong atau total `0`) tanpa pengecekan otomatis, data kotor bisa langsung masuk ke tabel, menyulitkan admin saat rekap, dan berisiko membuat sistem luar ikut error.

## Solution
![Workflow Preview](workflow_preview.png)

Workflow n8n (`workflow_pesanan_masuk.json`) menangani alur pesanan masuk secara otomatis dalam beberapa tahap:
1. **Webhook (`POST`)**: menerima data pesanan dalam format JSON secara real-time (diuji memakai script Python `kirim_pesanan.py`).
2. **Validasi Pesanan (`IF` + `AND`)**: memastikan `nama` tidak kosong, `produk` tidak kosong, dan `total > 0`. Jika ada yang tidak sesuai, workflow langsung membalas status **`400`** (`validation_error`).
3. **Simpan Pesanan (`Data Table`)**: menyimpan data pesanan yang valid ke tabel `pesanan_masuk`.
4. **Kirim ke API Eksternal (`HTTP Request` `POST`)**: meneruskan data pesanan ke sistem luar menggunakan referensi node `$('Webhook')`.
5. **Error Handling (`Continue using error output`)**: jika pengiriman ke API eksternal berhasil, workflow membalas **`200`** dengan pesan yang menyapa nama pemesan. Jika API eksternal gagal, workflow tidak langsung berhenti dan tetap membalas **`502`** (`upstream_error`).

## Tools
- n8n v2.36.0 (Webhook, IF, Data Table, HTTP Request, Respond to Webhook)
- Python 3 (`requests`)
- REST API & JSON

## How to Run
1. Import file `workflow_pesanan_masuk.json` ke n8n.
2. Buat Data Table bernama `pesanan_masuk` dengan kolom `nama` (String), `produk` (String), dan `total` (Number), lalu hubungkan di node **Simpan Pesanan**.
3. Klik **Execute workflow** di n8n, sesuaikan `webhook_url` di `kirim_pesanan.py` dengan Test URL milikmu, lalu jalankan:
```bash
py kirim_pesanan.py
```

## Result
Data cacat otomatis ditolak dengan respons `400`, data valid otomatis tercatat rapi dan diteruskan ke API luar dengan respons `200`, serta kegagalan API eksternal tetap tertangani dengan respons `502` tanpa proses manual satu per satu.
