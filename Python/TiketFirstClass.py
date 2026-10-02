from TiketPesawat import TiketPesawat
from Penumpang import Penumpang

# Turunan dari kelas TiketPesawat khusus untuk kelas First Class (Penerapan Inheritance)
class TiketFirstClass(TiketPesawat):
    # Inisialisasi atribut dasar serta fasilitas khusus first class
    def __init__(self, id_tiket: str, kode: str, asal: str, tujuan: str, harga: float, penumpang: Penumpang, layanan_limo: bool, nomor_suite: str, layanan_butler: bool):
        super().__init__(id_tiket, kode, asal, tujuan, harga, penumpang) # Memanggil konstruktor kelas induk
        self.__layanan_limo = layanan_limo      # Boolean jemputan mobil limosin
        self.__nomor_suite = nomor_suite        # Nomor ruang privat suite
        self.__layanan_butler = layanan_butler  # Boolean asisten pribadi selama penerbangan

    # Getter dan Setter Layanan Limosin
    def is_layanan_limo(self) -> bool: 
        return self.__layanan_limo
    
    def set_layanan_limo(self, limo: bool): 
        self.__layanan_limo = limo

    # Getter dan Setter Nomor Suite
    def get_nomor_suite(self) -> str: 
        return self.__nomor_suite
    
    def set_nomor_suite(self, suite: str): 
        self.__nomor_suite = suite

    # Getter dan Setter Layanan Butler
    def is_layanan_butler(self) -> bool: 
        return self.__layanan_butler
    
    def set_layanan_butler(self, butler: bool): 
        self.__layanan_butler = butler

    # Override hitung_harga_total: Kalkulasi biaya fasilitas premium first class (Penerapan Polymorphism)
    def hitung_harga_total(self) -> float:
        biaya_limo = 1000000 if self.__layanan_limo else 0
        biaya_butler = 1500000 if self.__layanan_butler else 0
        return self._harga_dasar + biaya_limo + biaya_butler + 2000000

    # Override cetak_rincian: Menampilkan detail fasilitas first class (Penerapan Polymorphism)
    def cetak_rincian(self):
        print("=== TIKET FIRST CLASS ===")
        print(f"ID Tiket          : {self._id_tiket}")
        print(f"Kode Penerbangan  : {self._kode_penerbangan} ({self._kota_asal} -> {self._kota_tujuan})")
        print(f"Harga Dasar       : Rp {self._harga_dasar:,.2f}")
        print("Data Penumpang    :")
        self._penumpang.cetak_info()
        print(f"Layanan Limosin   : {'Ya' if self.__layanan_limo else 'Tidak'}")
        print(f"Nomor Private Suite: {self.__nomor_suite}")
        print(f"Personal Butler   : {'Ya' if self.__layanan_butler else 'Tidak'}")
        print(f"TOTAL HARGA       : Rp {self.hitung_harga_total():,.2f}\n")