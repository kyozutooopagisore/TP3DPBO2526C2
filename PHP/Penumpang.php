<?php

// Kelas Penumpang menyimpan identitas penumpang (Penerapan Encapsulation)
class Penumpang {
    private string $nama;
    private string $nomorPaspor;
    private string $nomorTelepon;

    // Konstruktor inisialisasi data penumpang
    public function __construct(string $nama, string $nomorPaspor, string $nomorTelepon) {
        $this->nama = $nama;
        $this->nomorPaspor = $nomorPaspor;
        $this->nomorTelepon = $nomorTelepon;
    }

    // Getter dan Setter Penumpang
    public function getNama(): string { return $this->nama; }
    public function setNama(string $nama): void { $this->nama = $nama; }

    public function getNomorPaspor(): string { return $this->nomorPaspor; }
    public function setNomorPaspor(string $paspor): void { $this->nomorPaspor = $paspor; }

    public function getNomorTelepon(): string { return $this->nomorTelepon; }
    public function setNomorTelepon(string $hp): void { $this->nomorTelepon = $hp; }

    // Method mencetak informasi lengkap penumpang
    public function cetakInfo(): void {
        echo "    - Nama Penumpang  : " . $this->nama . "\n";
        echo "    - Nomor Paspor    : " . $this->nomorPaspor . "\n";
        echo "    - Nomor Telepon   : " . $this->nomorTelepon . "\n";
    }
}