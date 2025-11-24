class ManajerInventori:
    def __init__(self):
        self.inventori = {}

    def tambah_barang(self, nama, jumlah):
        if jumlah > 0:
            if nama in self.inventori:
                self.inventori[nama] += jumlah
            else:
                self.inventori[nama] = jumlah
            return f"Berhasil menambah {jumlah} {nama}. Total: {self.inventori[nama]}"
        return "Jumlah barang harus positif"

    def hapus_barang(self, nama, jumlah):
        if nama not in self.inventori:
            return f"{nama} tidak ditemukan dalam inventori"

        if 0 < jumlah <= self.inventori[nama]:
            self.inventori[nama] -= jumlah
            return f"Berhasil mengurangi {jumlah} {nama}. Sisa: {self.inventori[nama]}"
        return "Stok tidak mencukupi atau jumlah tidak valid"

    def lihat_inventori(self):
        if not self.inventori:
            return "Inventori kosong"
        
        hasil = "== Daftar Inventori ==\n"
        for barang, stok in self.inventori.items():
            hasil += f"- {barang}: {stok}\n"
        return hasil


# Testing
inv = ManajerInventori()

print(inv.tambah_barang("Buku", 10))
print(inv.tambah_barang("Pulpen", 5))
print(inv.tambah_barang("Buku", 3))

print(inv.hapus_barang("Pulpen", 2))
print(inv.hapus_barang("Buku", 4))

print(inv.lihat_inventori())
