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

# ----------------------------------------------------------
# Fitur 3: Analisis Log (hitung_gagal)
# ----------------------------------------------------------
def hitung_gagal(log):
    jumlah_gagal = 0
    for baris in log:
        teks = baris.lower()
        if "failed" in teks or "gagal" in teks or "failure" in teks:
            jumlah_gagal += 1
    return jumlah_gagal


def hitung_error(log):
    jumlah_error = 0
    for baris in log:
        if "error" in baris.lower():
            jumlah_error += 1
    return jumlah_error


def menu_analisis_log():
    try:
        with open(BERKAS_LOG, "r", encoding="utf-8") as f:
            baris_log = f.readlines()

        total_baris = len(baris_log)
        total_gagal = hitung_gagal(baris_log)
        total_error = hitung_error(baris_log)

        print("Berkas log      :", BERKAS_LOG)
        print("Total baris log :", total_baris)
        print("Percobaan gagal :", total_gagal)
        print("Jumlah error    :", total_error)

    except FileNotFoundError:
        print("Berkas", BERKAS_LOG, "tidak ditemukan. Analisis log dilewati.")

    except PermissionError:
        print("Tidak memiliki izin untuk membaca berkas", BERKAS_LOG)

# ----------------------------------------------------------
# Fitur 4: Cek Integritas Berkas (Fungsi Pekan IX)
# ----------------------------------------------------------
def hitung_sha256(nama_berkas):
    with open(nama_berkas, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def menu_integritas():
    try:
        hash_sekarang = hitung_sha256(BERKAS_CONFIG)

        with open(BERKAS_BASELINE, "r", encoding="utf-8") as f:
            baseline = f.read().strip()

        print("Hash sekarang :", hash_sekarang[:16])
        print("Hash baseline :", baseline[:16])

        if hash_sekarang == baseline:
            print("Status: Berkas tidak berubah.")
        else:
            print("PERINGATAN: Integritas berkas berubah!")

    except FileNotFoundError as e:
        print("Berkas tidak ditemukan:", e.filename)

    except PermissionError:
        print("Tidak memiliki izin untuk membaca berkas.")

# ----------------------------------------------------------
# Penyimpanan Laporan Saat Keluar
# ----------------------------------------------------------
def tulis_laporan(nama_berkas, ports):
    try:
        with open(nama_berkas, "w", encoding="utf-8") as f:
            for port in ports:
                f.write("port " + str(port) + "\n")
        return True
    except OSError as e:
        print("Gagal menulis laporan ke", nama_berkas, ":", e)
        return False

# ==========================================================
# 4. Program Utama (Menu CLI)
# ==========================================================
def main():
    ports = muat_port(BERKAS_PORTS)
    print("Data port dimuat:", ports)

    while True:
        print()
        print("=" * 15 + " TOOLKIT RKS " + "=" * 15)
        print("1. Cek port")
        print("2. Hash teks")
        print("3. Analisis log")
        print("4. Cek integritas berkas")
        print("0. Keluar")

        pilih = input("Pilih menu [1/2/3/4/0]: ").strip()

        if pilih == "1":
            menu_cek_port(ports)

        elif pilih == "2":
            menu_hash()

        elif pilih == "3":
            menu_analisis_log()

        elif pilih == "4":
            menu_integritas()

        elif pilih == "0":
            if tulis_laporan(BERKAS_LAPORAN, ports):
                print("Laporan berhasil ditulis ke", BERKAS_LAPORAN)
            print("Program selesai. Sampai jumpa.")
            break

        else:
            print("Pilihan", pilih, "tidak dikenal.")


# ==========================================================
# 5. Titik Mulai Program
# ==========================================================
if __name__ == "__main__":
    main()