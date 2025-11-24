class Mahasiswa:
    # Class attribute
    universitas = "STITEK Bontang"

    # Constructor
    def __init__(self, nama, nim, jurusan, ipk=0.0):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan
        self.ipk = ipk

    # Method b
    def perkenalan_diri(self):
        return (f"Nama: {self.nama}, NIM: {self.nim}, "
                f"Jurusan: {self.jurusan}, Universitas: {Mahasiswa.universitas}")

    # Method c
    def update_ipk(self, ipk_baru):
        if 0.0 <= ipk_baru <= 4.0:
            self.ipk = ipk_baru
            return f"IPK {self.nama} berhasil diperbarui menjadi {self.ipk}"
        return "IPK tidak valid"

    # Method d
    def predikat_kelulusan(self):
        if self.ipk >= 3.5:
            return "Cum Laude"
        elif self.ipk >= 3.0:
            return "Sangat Memuaskan"
        elif self.ipk >= 2.5:
            return "Memuaskan"
        elif self.ipk >= 2.0:
            return "Lulus"
        else:
            return "Belum Lulus"


# ==========================
# INSTANSIASI (Langkah 4)
# ==========================

m1 = Mahasiswa("Firman", "202412012", "Teknik Informatika", 3.6)
m2 = Mahasiswa("Danis", "202412030", "Sistem Informasi", 2.9)
m3 = Mahasiswa("Galang", "202412025", "Bisnis Digital", 1.8)

# Demonstrasi semua method
print(m1.perkenalan_diri())
print(m1.predikat_kelulusan())

print(m2.perkenalan_diri())
print(m2.predikat_kelulusan())

print(m3.perkenalan_diri())
print(m3.predikat_kelulusan())

# Update IPK (contoh)
print(m3.update_ipk(2.7))
print(m3.predikat_kelulusan())
