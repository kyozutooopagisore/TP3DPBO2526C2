from TiketPesawat import TiketPesawat
from Penumpang import Penumpang

# Turunan dari kelas TiketPesawat khusus untuk tiket kelas bisnis (Penerapan Inheritance)
class TiketBisnis(TiketPesawat):
    # Inisialisasi atribut dasar serta fasilitas khusus kelas bisnis
    def __init__(self, id_tiket: str, kode: str, asal: str, tujuan: str, harga: float, penumpang: Penumpang, akses_lounge: bool, nomor_kursi: str, menu_gourmet: str):
        super().__init__(id_tiket, kode, asal, tujuan, harga, penumpang) # Memanggil konstruktor kelas induk
        self.__akses_lounge = akses_lounge  # Boolean hak masuk lounge VIP
        self.__nomor_kursi = nomor_kursi    # Nomor posisi duduk
        self.__menu_gourmet = menu_gourmet  # Nama pilihan menu makanan mewah

    # Getter dan Setter Akses Lounge
    def is_akses_lounge(self) -> bool: 
        return self.__akses_lounge
    
    def set_akses_lounge(self, akses: bool): 
        self.__akses_lounge = akses

    # Getter dan Setter Nomor Kursi
    def get_nomor_kursi(self) -> str: 
        return self.__nomor_kursi
    
    def set_nomor_kursi(self, kursi: str): 
        self.__nomor_kursi = kursi

    # Getter dan Setter Menu Gourmet
    def get_menu_gourmet(self) -> str: 
        return self.__menu_gourmet
    
    def set_menu_gourmet(self, menu: str): 
        self.__menu_gourmet = menu

    # Override hitung_harga_total: Menambahkan biaya lounge dan surcharge bisnis (Penerapan Polymorphism)
    def hitung_harga_total(self) -> float:
        biaya_lounge = 500000 if self.__akses_lounge else 0
        return self._harga_dasar + biaya_lounge + 300000

    # Override cetak_rincian: Menampilkan detail spesifik tiket bisnis (Penerapan Polymorphism)
    def cetak_rincian(self):
        print("=== TIKET BISNIS ===")
        print(f"ID Tiket          : {self._id_tiket}")
        print(f"Kode Penerbangan  : {self._kode_penerbangan} ({self._kota_asal} -> {self._kota_tujuan})")
        print(f"Harga Dasar       : Rp {self._harga_dasar:,.2f}")
        print("Data Penumpang    :")
        self._penumpang.cetak_info()
        print(f"Akses Lounge VIP  : {'Ya' if self.__akses_lounge else 'Tidak'}")
        print(f"Nomor Kursi       : {self.__nomor_kursi}")
        print(f"Menu Gourmet      : {self.__menu_gourmet}")
        print(f"TOTAL HARGA       : Rp {self.hitung_harga_total():,.2f}\n")