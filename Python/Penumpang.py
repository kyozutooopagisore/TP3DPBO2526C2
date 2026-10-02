class Penumpang:
    # Inisialisasi atribut privat identitas penumpang (Penerapan Encapsulation)
    def __init__(self, nama: str, nomor_paspor: str, nomor_telepon: str):
        self.__nama = nama            # Menyimpan nama lengkap penumpang
        self.__nomor_paspor = nomor_paspor  # Menyimpan nomor paspor penumpang
        self.__nomor_telepon = nomor_telepon # Menyimpan nomor kontak penumpang

    # Getter untuk mengambil nilai nama
    def get_nama(self) -> str:
        return self.__nama

    # Setter untuk mengubah nilai nama
    def set_nama(self, nama: str):
        self.__nama = nama

    # Getter untuk mengambil nomor paspor
    def get_nomor_paspor(self) -> str:
        return self.__nomor_paspor

    # Setter untuk mengubah nomor paspor
    def set_nomor_paspor(self, paspor: str):
        self.__nomor_paspor = paspor

    # Getter untuk mengambil nomor telepon
    def get_nomor_telepon(self) -> str:
        return self.__nomor_telepon

    # Setter untuk mengubah nomor telepon
    def set_nomor_telepon(self, hp: str):
        self.__nomor_telepon = hp

    # Method untuk mencetak rincian identitas penumpang
    def cetak_info(self):
        print(f"    - Nama Penumpang  : {self.__nama}")
        print(f"    - Nomor Paspor    : {self.__nomor_paspor}")
        print(f"    - Nomor Telepon   : {self.__nomor_telepon}")