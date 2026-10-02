#ifndef TIKETPESAWAT_H
#define TIKETPESAWAT_H

#include <iostream>
#include <string>
#include "Penumpang.h"

using namespace std;

// Kelas Abstrak TiketPesawat sebagai dasar semua jenis tiket (Penerapan Abstraction)
class TiketPesawat {
protected:
    string idTiket;
    string kodePenerbangan;
    string kotaAsal;
    string kotaTujuan;
    double hargaDasar;
    Penumpang penumpang; // Relasi Composition: Menampung objek Penumpang

public:
    // Konstruktor kelas abstrak
    TiketPesawat(string idTiket, string kode, string asal, string tujuan, double harga, Penumpang penumpang)
        : idTiket(idTiket), kodePenerbangan(kode), kotaAsal(asal), kotaTujuan(tujuan), hargaDasar(harga), penumpang(penumpang) {}

    // Destruktor virtual untuk memory management
    virtual ~TiketPesawat() {}

    // Getter dan Setter TiketPesawat
    string getIdTiket() const { return idTiket; }
    void setIdTiket(string id) { idTiket = id; }

    string getKodePenerbangan() const { return kodePenerbangan; }
    void setKodePenerbangan(string kode) { kodePenerbangan = kode; }

    string getKotaAsal() const { return kotaAsal; }
    void setKotaAsal(string asal) { kotaAsal = asal; }

    string getKotaTujuan() const { return kotaTujuan; }
    void setKotaTujuan(string tujuan) { kotaTujuan = tujuan; }

    double getHargaDasar() const { return hargaDasar; }
    void setHargaDasar(double harga) { hargaDasar = harga; }

    Penumpang getPenumpang() const { return penumpang; }
    void setPenumpang(Penumpang p) { penumpang = p; }

    // Pure Virtual Methods wajib di-override kelas turunan
    virtual double hitungHargaTotal() const = 0;
    virtual void cetakRincian() const = 0;
};

#endif