
import os

FILE_NAME = "database_mahasiswa.txt"

class Mahasiswa:
    def __init__(self, nim, nama, tugas=0, uts=0, uas=0, hadir=0, total=0):
        self.nim = nim
        self.nama = nama
        self.tugas = float(tugas)
        self.uts = float(uts)
        self.uas = float(uas)
        self.hadir = int(hadir)
        self.total = int(total)

    def nilai_akhir(self, *bobot):
        b_tugas, b_uts, b_uas = bobot
        return (b_tugas * self.tugas) + (b_uts * self.uts) + (b_uas * self.uas)

    def grade(self, nilai):
        if nilai >= 85:
            return 'A'
        elif nilai >= 70:
            return 'B'
        elif nilai >= 55:
            return 'C'
        elif nilai >= 40:
            return 'D'
        else:
            return 'E'

    def persentase_hadir(self):
        return 0 if self.total == 0 else (self.hadir / self.total) * 100

    def to_line(self):
        return f"{self.nim}|{self.nama}|{self.tugas}|{self.uts}|{self.uas}|{self.hadir}|{self.total}\n"


def load_data():
    data = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r') as f:
            for line in f:
                nim, nama, tugas, uts, uas, hadir, total = line.strip().split('|')
                data.append(Mahasiswa(nim, nama, tugas, uts, uas, hadir, total))
    return data


def save_data(data):
    with open(FILE_NAME, 'w') as f:
        for m in data:
            f.write(m.to_line())


def tambah_mahasiswa(data):
    nim = input("NIM: ")
    if any(m.nim == nim for m in data):
        print("NIM sudah terdaftar")
        return
    nama = input("Nama: ")
    data.append(Mahasiswa(nim, nama))
    print("Mahasiswa berhasil ditambahkan")


def input_nilai(data):
    nim = input("NIM: ")
    for m in data:
        if m.nim == nim:
            m.tugas = float(input("Nilai Tugas (0-100): "))
            m.uts = float(input("Nilai UTS (0-100): "))
            m.uas = float(input("Nilai UAS (0-100): "))
            print("Nilai berhasil diinput")
            return
    print("Mahasiswa tidak ditemukan")


def input_presensi(data):
    pertemuan = int(input("Pertemuan ke-: "))
    jenis = "Teori" if pertemuan % 2 == 1 else "Praktikum"
    print(f"Jenis Pertemuan: {jenis}")

    for m in data:
        status = input(f"{m.nama} (Hadir/Izin/Alpha): ").lower()
        m.total += 1
        if status == 'hadir':
            m.hadir += 1


def laporan(data):
    print("\n--- LAPORAN MAHASISWA ---")
    print("{:<10} {:<15} {:<6} {:<6} {:<8}".format("NIM", "Nama", "NA", "Grade", "%Hadir"))
    for m in data:
        na = m.nilai_akhir(0.3, 0.35, 0.35)
        print("{:<10} {:<15} {:<6.2f} {:<6} {:<7.1f}".format(
            m.nim, m.nama, na, m.grade(na), m.persentase_hadir()
        ))


def menu():
    data = load_data()
    while True:
        print("\n--- MENU UTAMA ---")
        print("1. Tambah Mahasiswa")
        print("2. Input Nilai")
        print("3. Input Presensi")
        print("4. Laporan")
        print("5. Simpan & Keluar")

        pilih = input("Pilih (1-5): ")
        if pilih == '1':
            tambah_mahasiswa(data)
        elif pilih == '2':
            input_nilai(data)
        elif pilih == '3':
            input_presensi(data)
        elif pilih == '4':
            laporan(data)
        elif pilih == '5':
            save_data(data)
            print(" Data tersimpan. Program selesai.")
            break
        else:
            print(" Pilihan tidak valid")


if __name__ == '__main__':
    menu()
