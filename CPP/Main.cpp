#include <iostream>
#include "Penumpang.h"
#include "TiketEkonomi.h"
#include "TiketBisnis.h"
#include "TiketFirstClass.h"
#include "AgenTiket.h"

using namespace std;

int main() {
    // Instansiasi objek agen utama
    AgenTiket agen("Garuda Travel Agency");

    // 1. Menampilkan data tiket sebelum penambahan dilakukan (Syarat TP3)
    cout << ">>> DOKUMENTASI DATA SEBELUM DITAMBAHKAN <<<" << endl;
    agen.tampilkanSemuaTiket();

    // Instansiasi objek-objek penumpang
    Penumpang p1("Budi Santoso", "A1234567", "08123456789");
    Penumpang p2("Siti Nurhaliza", "B9876543", "08987654321");
    Penumpang p3("Dedi Wijaya", "C5554443", "08555444333");

    // Penambahan data tiket secara statis (Syarat TP3)
    agen.tambahTiket(new TiketEkonomi("TKT-001", "GA-310", "Jakarta", "Bali", 1500000.0, p1, 25, "24A", true));
    agen.tambahTiket(new TiketBisnis("TKT-002", "GA-420", "Jakarta", "Singapore", 4500000.0, p2, true, "05B", "Wagyu Steak"));
    agen.tambahTiket(new TiketFirstClass("TKT-003", "GA-880", "Jakarta", "Tokyo", 12000000.0, p3, true, "Suite-01", true));

    // 2. Menampilkan data tiket sesudah penambahan dilakukan (Syarat TP3)
    cout << ">>> DOKUMENTASI DATA SESUDAH DITAMBAHKAN <<<" << endl;
    agen.tampilkanSemuaTiket();

    return 0;
}