class Kendaraan:
    # Class attribute
    bahan_bakar = "Bensin"

    # Constructor
    def __init__(self, merk, warna, tahun):
        self.merk = merk      # instance attribute
        self.warna = warna    # instance attribute
        self.tahun = tahun    # instance attribute

    def info_kendaraan(self):
        return f"Kendaraan {self.merk} warna {self.warna} (Tahun {self.tahun})"

# Instansiasi object
k1 = Kendaraan("Honda", "Merah", 2020)
k2 = Kendaraan("Yamaha", "Hitam", 2022)

print(k1.info_kendaraan()) 
print(k2.info_kendaraan()) 
print(f"Bahan bakar: {Kendaraan.bahan_bakar}")