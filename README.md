# Toolkit RKS

Program CLI (*Command-Line Interface*) berbasis Python untuk pemeriksaan keamanan dasar sebagai tugas praktikum Pekan X mata kuliah Dasar Keamanan Siber / Algoritma dan Pemrograman (RKS101).

**Identitas Mahasiswa:**
- **Nama:** Muhammad Sheik Al Malik
- **NIM:** 4332601019
- **Kelas:** RKS 1A Regular Pagi

## Fitur Program
1. **Cek port** — Memvalidasi nomor port (rentang `1–65535`), mendeteksi port berisiko (`21`, `23`, `3389`), dan mencatat port valid ke daftar laporan.
2. **Hash teks** — Menghasilkan nilai hash SHA-256 (16 karakter pertama) dari teks masukan pengguna.
3. **Analisis log** — Membaca berkas `auth.log` untuk menghitung total baris log, percobaan login gagal (`failed`/`gagal`/`failure`), dan jumlah kemunculan `error`.
4. **Cek integritas berkas** — Membandingkan hash SHA-256 berkas `config.txt` saat ini dengan hash acuan pada `baseline.txt`.
5. **Keluar** — Menyimpan seluruh daftar port tervalidasi ke dalam `laporan.txt` sebelum program berhenti.

## Struktur Berkas
- `P10-4332601019-MUHAMMAD_SHEIK_AL_MALIK.py` — Skrip utama program CLI.
- `ports.txt` — Daftar nomor port awal yang dimuat saat program dijalankan.
- `config.txt` — Berkas konfigurasi target pemeriksaan integritas.
- `baseline.txt` — Hash SHA-256 acuan milik `config.txt`.
- `auth.log` — Berkas log autentikasi untuk fitur analisis log.
- `laporan.txt` — Berkas hasil keluaran daftar port (diabaikan oleh Git melalui `.gitignore`).

## Cara Menjalankan
1. Pastikan Python 3 sudah terpasang di sistem.
2. Clone repositori dan masuk ke direktori proyek:
   ```bash
   git clone [https://github.com/morganuy17/toolkit-rks.git](https://github.com/morganuy17/toolkit-rks.git)
   cd toolkit-rks