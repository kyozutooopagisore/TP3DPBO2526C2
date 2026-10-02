from TiketPesawat import TiketPesawat
from Penumpang import Penumpang

# Turunan dari kelas TiketPesawat khusus untuk tiket kelas ekonomi (Penerapan Inheritance)
class TiketEkonomi(TiketPesawat):
    # Inisialisasi atribut dasar serta fasilitas khusus kelas ekonomi
    def __init__(self, id_tiket: str, kode: str, asal: str, tujuan: str, harga: float, penumpang: Penumpang, kuota_bagasi: int, nomor_kursi: str, opsi_makanan: bool):
        super().__init__(id_tiket, kode, asal, tujuan, harga, penumpang) # Memanggil konstruktor kelas induk
        self.__kuota_bagasi = kuota_bagasi  # Jatah bagasi dalam kilogram
        self.__nomor_kursi = nomor_kursi    # Nomor posisi duduk
        self.__opsi_makanan = opsi_makanan  # Boolean ketersediaan makanan di pesawat

    # Getter dan Setter Kuota Bagasi
    def get_kuota_bagasi(self) -> int: 
        return self.__kuota_bagasi
    
    def set_kuota_bagasi(self, k: int): 
        self.__kuota_bagasi = k

    # Getter dan Setter Nomor Kursi
    def get_nomor_kursi(self) -> str: 
        return self.__nomor_kursi
    
    def set_nomor_kursi(self, kursi: str): 
        self.__nomor_kursi = kursi

    # Getter dan Setter Opsi Makanan
    def is_opsi_makanan(self) -> bool: 
        return self.__opsi_makanan
    
    def set_opsi_makanan(self, opsi: bool): 
        self.__opsi_makanan = opsi

    # Override hitung_harga_total: Menambahkan biaya bagasi ekstra & makanan (Penerapan Polymorphism)
    def hitung_harga_total(self) -> float:
        biaya_bagasi = (self.__kuota_bagasi - 20) * 50000 if self.__kuota_bagasi > 20 else 0
        biaya_makan = 75000 if self.__opsi_makanan else 0
        return self._harga_dasar + biaya_bagasi + biaya_makan

    # Override cetak_rincian: Menampilkan detail spesifik tiket ekonomi (Penerapan Polymorphism)
    def cetak_rincian(self):
        print("=== TIKET EKONOMI ===")
        print(f"ID Tiket          : {self._id_tiket}")
        print(f"Kode Penerbangan  : {self._kode_penerbangan} ({self._kota_asal} -> {self._kota_tujuan})")
        print(f"Harga Dasar       : Rp {self._harga_dasar:,.2f}")
        print("Data Penumpang    :")
        self._penumpang.cetak_info()
        print(f"Kuota Bagasi      : {self.__kuota_bagasi} kg")
        print(f"Nomor Kursi       : {self.__nomor_kursi}")
        print(f"Inflight Meals    : {'Ya' if self.__opsi_makanan else 'Tidak'}")
        print(f"TOTAL HARGA       : Rp {self.hitung_harga_total():,.2f}\n")