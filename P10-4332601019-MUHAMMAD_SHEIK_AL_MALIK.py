# Nama  : Muhammad Sheik Al Malik
# NIM   : 4332601019
# Kelas : RKS 1A Regular Pagi

# ==========================================================
# 1. Import
# ==========================================================
import os
import hashlib

# Pastikan berkas dibuat/dibaca di folder yang sama dengan skrip ini
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# ==========================================================
# 2. Konstanta
# ==========================================================
PORT_BAHAYA = [21, 23, 3389]
BERKAS_PORTS = "ports.txt"
BERKAS_LAPORAN = "laporan.txt"
BERKAS_CONFIG = "config.txt"
BERKAS_BASELINE = "baseline.txt"
BERKAS_LOG = "auth.log"

# ==========================================================
# 3. Fungsi-Fungsi
# ==========================================================

# ----------------------------------------------------------
# Fitur 1: Memuat, Memvalidasi, dan Mengecek Port
# ----------------------------------------------------------
def muat_port(nama_berkas):
    ports = []

    try:
        with open(nama_berkas, "r", encoding="utf-8") as f:
            for baris in f:
                teks = baris.strip()

                if teks == "":
                    continue

                try:
                    port = int(teks)

                    if not 1 <= port <= 65535:
                        raise ValueError

                    ports.append(port)

                except ValueError:
                    print("Dilewati:", teks)

    except FileNotFoundError:
        print(nama_berkas, "tidak ditemukan. Data dimulai dari kosong.")

    return ports


def cek_port(port):
    if port in PORT_BAHAYA:
        return "berisiko"
    return "aman"


def menu_cek_port(ports):
    try:
        port = int(input("Masukkan nomor port: ").strip())

        if not 1 <= port <= 65535:
            print("Port harus berada di antara 1 sampai 65535.")
            return

        status = cek_port(port)
        print("Port", port, status)

        if port not in ports:
            ports.append(port)
            print("Port", port, "ditambahkan ke daftar laporan.")
        else:
            print("Port", port, "sudah ada di daftar laporan.")

    except ValueError:
        print("Port harus berupa angka.")

# ----------------------------------------------------------
# Fitur 2: Hash Teks SHA-256
# ----------------------------------------------------------
def hash_teks(teks):
    hasil = hashlib.sha256(teks.encode()).hexdigest()
    return hasil


def menu_hash():
    teks = input("Masukkan teks: ")
    hasil = hash_teks(teks)

    print("SHA-256:", hasil[:16])

