from abc import ABC, abstractmethod
from Penumpang import Penumpang

# Kelas abstrak dasar untuk semua jenis tiket penerbangan (Penerapan Abstraction)
class TiketPesawat(ABC):
    # Inisialisasi atribut protected yang akan diwariskan ke kelas anak
    def __init__(self, id_tiket: str, kode: str, asal: str, tujuan: str, harga: float, penumpang: Penumpang):
        self._id_tiket = id_tiket            # ID unik tiket
        self._kode_penerbangan = kode        # Kode maskapai/penerbangan
        self._kota_asal = asal               # Kota rute keberangkatan
        self._kota_tujuan = tujuan           # Kota rute tujuan
        self._harga_dasar = harga            # Tarif awal tiket
        self._penumpang = penumpang          # Relasi Composition: Menampung objek kelas Penumpang

    # Getter dan Setter untuk ID Tiket
    def get_id_tiket(self) -> str: 
        return self._id_tiket
    
    def set_id_tiket(self, id_t: str): 
        self._id_tiket = id_t

    # Getter dan Setter untuk Kode Penerbangan
    def get_kode_penerbangan(self) -> str: 
        return self._kode_penerbangan
    
    def set_kode_penerbangan(self, kode: str): 
        self._kode_penerbangan = kode

    # Getter dan Setter untuk Kota Asal
    def get_kota_asal(self) -> str: 
        return self._kota_asal
    
    def set_kota_asal(self, asal: str): 
        self._kota_asal = asal

    # Getter dan Setter untuk Kota Tujuan
    def get_kota_tujuan(self) -> str: 
        return self._kota_tujuan
    
    def set_kota_tujuan(self, tujuan: str): 
        self._kota_tujuan = tujuan

    # Getter dan Setter untuk Harga Dasar
    def get_harga_dasar(self) -> float: 
        return self._harga_dasar
    
    def set_harga_dasar(self, harga: float): 
        self._harga_dasar = harga

    # Getter dan Setter untuk Objek Penumpang
    def get_penumpang(self) -> Penumpang: 
        return self._penumpang
    
    def set_penumpang(self, p: Penumpang): 
        self._penumpang = p

    # Abstract Method wajib diisi oleh tiap kelas anak untuk kalkulasi biaya akhir
    @abstractmethod
    def hitung_harga_total(self) -> float:
        pass

    # Abstract Method wajib diisi oleh tiap kelas anak untuk mencetak data tiket
    @abstractmethod
    def cetak_rincian(self):
        pass