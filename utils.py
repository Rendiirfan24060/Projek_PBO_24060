def cek_tahun(tahun):
    if tahun < 2000:
        return "Kendaraan Lama"
    else:
        return "Kendaraan Baru"


def hitung_pajak(jenis):
    if jenis == "motor":
        return 150000
    elif jenis == "mobil":
        return 500000
    else:
        return 0
