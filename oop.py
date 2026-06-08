import math

class PraktikumPython:
    def __init__(self):
        # 1. Variabel dan Tipe Data
        self.angka = 10
        self.desimal = 3.14
        self.teks = "SMK Telkom Malang"
        self.data_list = [1, 2, 3, 4, 5]

    # 1. Variabel dan Tipe Data
    def variabel_dan_tipe_data(self):
        print("=== VARIABEL DAN TIPE DATA ===")
        print("Nilai Integer :", self.angka)
        print("Tipe :", type(self.angka))

        print("Nilai Float :", self.desimal)
        print("Tipe :", type(self.desimal))

        print("Nilai String :", self.teks)
        print("Tipe :", type(self.teks))

        print("Nilai List :", self.data_list)
        print("Tipe :", type(self.data_list))
        print()

    # 2. List dan Manipulasi
    def list_belanja(self):
        print("=== LIST BELANJA ===")

        belanja = ["beras", "minyak", "telur"]

        belanja.append("gula")
        belanja.append("kopi")

        print("Daftar Belanja:")
        for item in belanja:
            print("-", item)

        print()
        return belanja

    # 3. Dictionary
    def dictionary_belanja(self):
        print("=== DICTIONARY BELANJA ===")

        harga = {
            "beras": 12000,
            "minyak": 17000,
            "telur": 24000,
            "gula": 15000,
            "kopi": 20000
        }

        total = sum(harga.values())

        print("Daftar Harga:")
        for barang, harga_barang in harga.items():
            print(f"{barang} : Rp {harga_barang}")

        print(f"Total Harga = Rp {total}")
        print()

    # 4. Fungsi Luas dan Keliling Lingkaran
    def hitung_lingkaran(self, r):
        luas = math.pi * r * r
        keliling = 2 * math.pi * r
        return luas, keliling

    def tampilkan_lingkaran(self):
        print("=== LUAS DAN KELILING LINGKARAN ===")

        jari_jari = 7

        luas, keliling = self.hitung_lingkaran(jari_jari)

        print(f"Jari-jari : {jari_jari}")
        print(f"Luas      : {luas:.2f}")
        print(f"Keliling  : {keliling:.2f}")
        print()

    # 5. Percabangan
    def kategori_usia(self):
        print("=== KATEGORI USIA ===")

        usia = int(input("Masukkan usia: "))

        if 0 <= usia <= 13:
            print("Kategori: Anak")
        elif 14 <= usia <= 24:
            print("Kategori: Remaja")
        elif 25 <= usia <= 49:
            print("Kategori: Dewasa")
        else:
            print("Kategori: Lansia")


# Membuat objek
praktikum = PraktikumPython()

# Menjalankan semua method
praktikum.variabel_dan_tipe_data()
praktikum.list_belanja()
praktikum.dictionary_belanja()
praktikum.tampilkan_lingkaran()
praktikum.kategori_usia()