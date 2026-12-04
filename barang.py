class Barang:
    def __init__(self, stok, harga):
        self.__stok = stok
        self.__harga = harga

    def nilai(self):
        return self.__stok * self.__harga

    def garansi(self):
        return 'Tidak berlaku'


class BarangElektronik(Barang):
    def garansi(self):
        return 'Periksa garansi'


def ringkasan(daftar):
    hasil = {}
    total = 0
    for item in daftar:
        kelas = BarangElektronik if item['kategori'] == 'Elektronik' else Barang
        objek = kelas(item['stok'], item['harga'])
        hasil[item['id']] = {'nilai': objek.nilai(), 'garansi': objek.garansi()}
        total += objek.nilai()
    return hasil, total
