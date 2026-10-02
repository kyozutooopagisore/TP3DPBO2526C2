#ifndef TIKETEKONOMI_H
#define TIKETEKONOMI_H

#include <iomanip>
#include "TiketPesawat.h"

// Kelas TiketEkonomi turunan dari TiketPesawat (Penerapan Inheritance)
class TiketEkonomi : public TiketPesawat {
private:
    int kuotaBagasi;
    string nomorKursi;
    bool opsiMakanan;

public:
    // Konstruktor menginisialisasi atribut induk dan spesifik kelas ekonomi
    TiketEkonomi(string id, string kode, string asal, string tujuan, double harga, Penumpang p, int bagasi, string kursi, bool makanan)
        : TiketPesawat(id, kode, asal, tujuan, harga, p), kuotaBagasi(bagasi), nomorKursi(kursi), opsiMakanan(makanan) {}

    // Getter dan Setter TiketEkonomi
    int getKuotaBagasi() const { return kuotaBagasi; }
    void setKuotaBagasi(int bagasi) { kuotaBagasi = bagasi; }

    string getNomorKursi() const { return nomorKursi; }
    void setNomorKursi(string kursi) { nomorKursi = kursi; }

    bool getOpsiMakanan() const { return opsiMakanan; }
    void setOpsiMakanan(bool opsi) { opsiMakanan = opsi; }

    // Override kalkulasi harga total tiket ekonomi (Penerapan Polymorphism)
    double hitungHargaTotal() const override {
        double biayaBagasi = (kuotaBagasi > 20) ? (kuotaBagasi - 20) * 50000 : 0;
        double biayaMakan = opsiMakanan ? 75000 : 0;
        return hargaDasar + biayaBagasi + biayaMakan;
    }

    // Override cetak rincian tiket ekonomi secara lengkap (Penerapan Polymorphism)
    void cetakRincian() const override {
        cout << "=== TIKET EKONOMI ===" << endl;
        cout << "ID Tiket          : " << idTiket << endl;
        cout << "Kode Penerbangan  : " << kodePenerbangan << " (" << kotaAsal << " -> " << kotaTujuan << ")" << endl;
        cout << "Harga Dasar       : Rp " << fixed << setprecision(2) << hargaDasar << endl;
        cout << "Data Penumpang    :" << endl;
        penumpang.cetakInfo();
        cout << "Kuota Bagasi      : " << kuotaBagasi << " kg" << endl;
        cout << "Nomor Kursi       : " << nomorKursi << endl;
        cout << "Inflight Meals    : " << (opsiMakanan ? "Ya" : "Tidak") << endl;
        cout << "TOTAL HARGA       : Rp " << fixed << setprecision(2) << hitungHargaTotal() << endl << endl;
    }
};

#endif