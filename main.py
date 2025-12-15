from kendaraan import Motor, Mobil
from utils import cek_tahun, hitung_pajak

while True:
    print("\n=== SISTEM MANAJEMEN KENDARAAN ===")
    print("1. Input Motor")
    print("2. Input Mobil")
    print("3. Keluar")

    pilihan = input("Pilih menu (1/2/3): ")

    if pilihan == "1":
        merk = input("Masukkan merk motor: ")
        tahun = int(input("Masukkan tahun motor: "))
        jenis = input("Masukkan jenis motor: ")

        motor = Motor(merk, tahun, jenis)
        motor.info_motor()

        print("Kategori:", cek_tahun(tahun))
        print("Pajak:", hitung_pajak("motor"))

    elif pilihan == "2":
        merk = input("Masukkan merk mobil: ")
        tahun = int(input("Masukkan tahun mobil: "))
        pintu = int(input("Jumlah pintu: "))

        mobil = Mobil(merk, tahun, pintu)
        mobil.info_mobil()

        print("Kategori:", cek_tahun(tahun))
        print("Pajak:", hitung_pajak("mobil"))

    elif pilihan == "3":
        print("Terima kasih telah menggunakan program")
        break

    else:
        print("Pilihan tidak valid!")
