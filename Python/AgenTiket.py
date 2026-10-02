from typing import List
from TiketPesawat import TiketPesawat

# Kelas manager pengelola sekumpulan tiket (Penerapan Collection/Container)
class AgenTiket:
    # Inisialisasi nama agen beserta list kosong penampung tiket
    def __init__(self, nama_agen: str):
        self.__nama_agen = nama_agen                     # Nama agen perjalanan
        self.__daftar_tiket: List[TiketPesawat] = []    # List penyimpan objek-objek TiketPesawat

    # Getter dan Setter Nama Agen
    def get_nama_agen(self) -> str:
        return self.__nama_agen

    def set_nama_agen(self, nama: str):
        self.__nama_agen = nama

    # Getter Daftar Tiket
    def get_daftar_tiket(self) -> List[TiketPesawat]:
        return self.__daftar_tiket

    # Method penambahan data tiket ke dalam daftar
    def tambah_tiket(self, tiket: TiketPesawat):
        self.__daftar_tiket.append(tiket)

    # Method menampilkan seluruh isi transaksi tiket (Penerapan Polymorphism)
    def tampilkan_semua_tiket(self):
        print("==========================================")
        print(f" DAFTAR TRANSAKSI TIKET - AGEN {self.__nama_agen.upper()}")
        print("==========================================")
        
        # Penanganan jika kondisi daftar tiket masih belum terisi data
        if not self.__daftar_tiket:
            print("[ Belum ada transaksi tiket tersimpan. ]\n")
            return
            
        # Iterasi pemanggilan cetak_rincian() secara dinamis pada tiap tipe tiket
        for i, tiket in enumerate(self.__daftar_tiket, 1):
            print(f"--- Tiket ke-{i} ---")
            tiket.cetak_rincian()