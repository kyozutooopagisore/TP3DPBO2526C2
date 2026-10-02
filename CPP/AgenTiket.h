#ifndef AGENTIKET_H
#define AGENTIKET_H

#include <vector>
#include "TiketPesawat.h"

// Kelas AgenTiket pengelola kumpulan objek tiket
class AgenTiket {
private:
    string namaAgen;
    vector<TiketPesawat*> daftarTiket;

public:
    // Konstruktor agen tiket
    AgenTiket(string nama) : namaAgen(nama) {}

    // Destruktor membebaskan alokasi memori dinamis
    ~AgenTiket() {
        for (TiketPesawat* t : daftarTiket) {
            delete t;
        }
        daftarTiket.clear();
    }

    // Getter dan Setter AgenTiket
    string getNamaAgen() const { return namaAgen; }
    void setNamaAgen(string nama) { namaAgen = nama; }

    // Method menambahkan tiket ke daftar
    void tambahTiket(TiketPesawat* tiket) {
        daftarTiket.push_back(tiket);
    }

    // Method menampilkan seluruh transaksi tiket (Penerapan Polymorphism)
    void tampilkanSemuaTiket() const {
        cout << "==========================================" << endl;
        cout << " DAFTAR TRANSAKSI TIKET - AGEN " << namaAgen << endl;
        cout << "==========================================" << endl;

        if (daftarTiket.empty()) {
            cout << "[ Belum ada transaksi tiket tersimpan. ]\n" << endl;
            return;
        }

        for (size_t i = 0; i < daftarTiket.size(); ++i) {
            cout << "--- Tiket ke-" << (i + 1) << " ---" << endl;
            daftarTiket[i]->cetakRincian();
        }
    }
};

#endif