class Kendaraan:
    def __init__(self, merk, tahun):
        self.merk = merk
        self.tahun = tahun

    def info(self):
        print(f"Merk: {self.merk}")
        print(f"Tahun: {self.tahun}")


class Motor(Kendaraan):
    def __init__(self, merk, tahun, jenis):
        super().__init__(merk, tahun)
        self.jenis = jenis

    def info_motor(self):
        self.info()
        print(f"Jenis Motor: {self.jenis}")


class Mobil(Kendaraan):
    def __init__(self, merk, tahun, jumlah_pintu):
        super().__init__(merk, tahun)
        self.jumlah_pintu = jumlah_pintu

    def info_mobil(self):
        self.info()
        print(f"Jumlah Pintu: {self.jumlah_pintu}")
