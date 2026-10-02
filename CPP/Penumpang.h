#ifndef PENUMPANG_H
#define PENUMPANG_H

#include <iostream>
#include <string>

using namespace std;

// Kelas Penumpang menyimpan identitas penumpang (Penerapan Encapsulation)
class Penumpang {
private:
    string nama;
    string nomorPaspor;
    string nomorTelepon;

public:
    // Konstruktor default dan bertaraf untuk inisialisasi data penumpang
    Penumpang() : nama(""), nomorPaspor(""), nomorTelepon("") {}
    Penumpang(string nama, string nomorPaspor, string nomorTelepon) {
        this->nama = nama;
        this->nomorPaspor = nomorPaspor;
        this->nomorTelepon = nomorTelepon;
    }

    // Getter dan Setter atribut Penumpang
    string getNama() const { return nama; }
    void setNama(string nama) { this->nama = nama; }

    string getNomorPaspor() const { return nomorPaspor; }
    void setNomorPaspor(string paspor) { this->nomorPaspor = paspor; }

    string getNomorTelepon() const { return nomorTelepon; }
    void setNomorTelepon(string hp) { this->nomorTelepon = hp; }

    // Method mencetak informasi lengkap penumpang
    void cetakInfo() const {
        cout << "    - Nama Penumpang  : " << nama << endl;
        cout << "    - Nomor Paspor    : " << nomorPaspor << endl;
        cout << "    - Nomor Telepon   : " << nomorTelepon << endl;
    }
};

#endif