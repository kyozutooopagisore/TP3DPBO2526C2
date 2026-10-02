<?php

require_once 'TiketPesawat.php';

// Kelas AgenTiket pengelola kumpulan objek tiket
class AgenTiket {
    private string $namaAgen;
    private array $daftarTiket = [];

    // Konstruktor agen tiket
    public function __construct(string $namaAgen) {
        $this->namaAgen = $namaAgen;
    }

    // Getter dan Setter AgenTiket
    public function getNamaAgen(): string { return $this->namaAgen; }
    public function setNamaAgen(string $nama): void { $this->namaAgen = $nama; }

    // Method menambahkan tiket ke daftar
    public function tambahTiket(TiketPesawat $tiket): void {
        $this->daftarTiket[] = $tiket;
    }

    // Method menampilkan seluruh transaksi tiket (Penerapan Polymorphism)
    public function tampilkanSemuaTiket(): void {
        echo "==========================================\n";
        echo " DAFTAR TRANSAKSI TIKET - AGEN " . strtoupper($this->namaAgen) . "\n";
        echo "==========================================\n";

        if (empty($this->daftarTiket)) {
            echo "[ Belum ada transaksi tiket tersimpan. ]\n\n";
            return;
        }

        foreach ($this->daftarTiket as $i => $tiket) {
            echo "--- Tiket ke-" . ($i + 1) . " ---\n";
            $tiket->cetakRincian();
        }
    }
}