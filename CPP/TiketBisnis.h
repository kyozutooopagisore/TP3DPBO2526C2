#ifndef TIKETBISNIS_H
#define TIKETBISNIS_H

#include <iomanip>
#include "TiketPesawat.h"

// Kelas TiketBisnis turunan dari TiketPesawat (Penerapan Inheritance)
class TiketBisnis : public TiketPesawat {
private:
    bool aksesLounge;
    string nomorKursi;
    string menuGourmet;

public:
    // Konstruktor menginisialisasi atribut induk dan spesifik kelas bisnis
    TiketBisnis(string id, string kode, string asal, string tujuan, double harga, Penumpang p, bool lounge, string kursi, string menu)
        : TiketPesawat(id, kode, asal, tujuan, harga, p), aksesLounge(lounge), nomorKursi(kursi), menuGourmet(menu) {}

    // Getter dan Setter TiketBisnis
    bool getAksesLounge() const { return aksesLounge; }
    void setAksesLounge(bool akses) { aksesLounge = akses; }

    string getNomorKursi() const { return nomorKursi; }
    void setNomorKursi(string kursi) { nomorKursi = kursi; }

    string getMenuGourmet() const { return menuGourmet; }
    void setMenuGourmet(string menu) { menuGourmet = menu; }

    // Override kalkulasi harga total tiket bisnis (Penerapan Polymorphism)
    double hitungHargaTotal() const override {
        double biayaLounge = aksesLounge ? 500000 : 0;
        return hargaDasar + biayaLounge + 300000;
    }

    // Override cetak rincian tiket bisnis secara lengkap (Penerapan Polymorphism)
    void cetakRincian() const override {
        cout << "=== TIKET BISNIS ===" << endl;
        cout << "ID Tiket          : " << idTiket << endl;
        cout << "Kode Penerbangan  : " << kodePenerbangan << " (" << kotaAsal << " -> " << kotaTujuan << ")" << endl;
        cout << "Harga Dasar       : Rp " << fixed << setprecision(2) << hargaDasar << endl;
        cout << "Data Penumpang    :" << endl;
        penumpang.cetakInfo();
        cout << "Akses Lounge VIP  : " << (aksesLounge ? "Ya" : "Tidak") << endl;
        cout << "Nomor Kursi       : " << nomorKursi << endl;
        cout << "Menu Gourmet      : " << menuGourmet << endl;
        cout << "TOTAL HARGA       : Rp " << fixed << setprecision(2) << hitungHargaTotal() << endl << endl;
    }
};

#endif