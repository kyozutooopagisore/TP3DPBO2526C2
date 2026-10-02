#ifndef TIKETFIRSTCLASS_H
#define TIKETFIRSTCLASS_H

#include <iomanip>
#include "TiketPesawat.h"

// Kelas TiketFirstClass turunan dari TiketPesawat (Penerapan Inheritance)
class TiketFirstClass : public TiketPesawat {
private:
    bool layananLimo;
    string nomorSuite;
    bool layananButler;

public:
    // Konstruktor menginisialisasi atribut induk dan spesifik first class
    TiketFirstClass(string id, string kode, string asal, string tujuan, double harga, Penumpang p, bool limo, string suite, bool butler)
        : TiketPesawat(id, kode, asal, tujuan, harga, p), layananLimo(limo), nomorSuite(suite), layananButler(butler) {}

    // Getter dan Setter TiketFirstClass
    bool getLayananLimo() const { return layananLimo; }
    void setLayananLimo(bool limo) { layananLimo = limo; }

    string getNomorSuite() const { return nomorSuite; }
    void setNomorSuite(string suite) { nomorSuite = suite; }

    bool getLayananButler() const { return layananButler; }
    void setLayananButler(bool butler) { layananButler = butler; }

    // Override kalkulasi harga total First Class (Penerapan Polymorphism)
    double hitungHargaTotal() const override {
        double biayaLimo = layananLimo ? 1000000 : 0;
        double biayaButler = layananButler ? 1500000 : 0;
        return hargaDasar + biayaLimo + biayaButler + 2000000;
    }

    // Override cetak rincian tiket First Class (Penerapan Polymorphism)
    void cetakRincian() const override {
        cout << "=== TIKET FIRST CLASS ===" << endl;
        cout << "ID Tiket          : " << idTiket << endl;
        cout << "Kode Penerbangan  : " << kodePenerbangan << " (" << kotaAsal << " -> " << kotaTujuan << ")" << endl;
        cout << "Harga Dasar       : Rp " << fixed << setprecision(2) << hargaDasar << endl;
        cout << "Data Penumpang    :" << endl;
        penumpang.cetakInfo();
        cout << "Layanan Limosin   : " << (layananLimo ? "Ya" : "Tidak") << endl;
        cout << "Nomor Private Suite: " << nomorSuite << endl;
        cout << "Personal Butler   : " << (layananButler ? "Ya" : "Tidak") << endl;
        cout << "TOTAL HARGA       : Rp " << fixed << setprecision(2) << hitungHargaTotal() << endl << endl;
    }
};

#endif