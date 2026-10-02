from Penumpang import Penumpang
from TiketEkonomi import TiketEkonomi
from TiketBisnis import TiketBisnis
from TiketFirstClass import TiketFirstClass
from AgenTiket import AgenTiket

if __name__ == "__main__":
    # Instansiasi objek agen utama
    agen = AgenTiket("Garuda Travel Agency")

    # 1. Menampilkan daftar tiket awal saat masih kosong (Syarat TP3)
    print(">>> DOKUMENTASI DATA SEBELUM DITAMBAHKAN <<<")
    agen.tampilkan_semua_tiket()

    # Membuat objek-objek penumpang
    p1 = Penumpang("Budi Santoso", "A1234567", "08123456789")
    p2 = Penumpang("Siti Nurhaliza", "B9876543", "08987654321")
    p3 = Penumpang("Dedi Wijaya", "C5554443", "08555444333")

    # Penambahan data tiket secara statis sesuai aturan TP3
    agen.tambah_tiket(TiketEkonomi("TKT-001", "GA-310", "Jakarta", "Bali", 1500000.0, p1, 25, "24A", True))
    agen.tambah_tiket(TiketBisnis("TKT-002", "GA-420", "Jakarta", "Singapore", 4500000.0, p2, True, "05B", "Wagyu Steak"))
    agen.tambah_tiket(TiketFirstClass("TKT-003", "GA-880", "Jakarta", "Tokyo", 12000000.0, p3, True, "Suite-01", True))

    # 2. Menampilkan kembali daftar tiket setelah data dimasukkan (Syarat TP3)
    print(">>> DOKUMENTASI DATA SESUDAH DITAMBAHKAN <<<")
    agen.tampilkan_semua_tiket()