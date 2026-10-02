<?php

require_once 'TiketPesawat.php';

// Kelas TiketFirstClass turunan dari TiketPesawat (Penerapan Inheritance)
class TiketFirstClass extends TiketPesawat {
    private bool $layananLimo;
    private string $nomorSuite;
    private bool $layananButler;

    // Konstruktor menginisialisasi atribut induk dan spesifik first class
    public function __construct(string $id, string $kode, string $asal, string $tujuan, float $harga, Penumpang $p, bool $limo, string $suite, bool $butler) {
        parent::__construct($id, $kode, $asal, $tujuan, $harga, $p);
        $this->layananLimo = $limo;
        $this->nomorSuite = $suite;
        $this->layananButler = $butler;
    }

    // Getter dan Setter TiketFirstClass
    public function isLayananLimo(): bool { return $this->layananLimo; }
    public function setLayananLimo(bool $limo): void { $this->layananLimo = $limo; }

    public function getNomorSuite(): string { return $this->nomorSuite; }
    public function setNomorSuite(string $suite): void { $this->nomorSuite = $suite; }

    public function isLayananButler(): bool { return $this->layananButler; }
    public function setLayananButler(bool $butler): void { $this->layananButler = $butler; }

    // Override kalkulasi harga total First Class (Penerapan Polymorphism)
    public function hitungHargaTotal(): float {
        $biayaLimo = $this->layananLimo ? 1000000 : 0;
        $biayaButler = $this->layananButler ? 1500000 : 0;
        return $this->hargaDasar + $biayaLimo + $biayaButler + 2000000;
    }

    // Override cetak rincian tiket First Class (Penerapan Polymorphism)
    public function cetakRincian(): void {
        echo "=== TIKET FIRST CLASS ===\n";
        echo "ID Tiket          : " . $this->idTiket . "\n";
        echo "Kode Penerbangan  : " . $this->kodePenerbangan . " (" . $this->kotaAsal . " -> " . $this->kotaTujuan . ")\n";
        echo "Harga Dasar       : Rp " . number_format($this->hargaDasar, 2, ',', '.') . "\n";
        echo "Data Penumpang    :\n";
        $this->penumpang->cetakInfo();
        echo "Layanan Limosin   : " . ($this->layananLimo ? "Ya" : "Tidak") . "\n";
        echo "Nomor Private Suite: " . $this->nomorSuite . "\n";
        echo "Personal Butler   : " . ($this->layananButler ? "Ya" : "Tidak") . "\n";
        echo "TOTAL HARGA       : Rp " . number_format($this->hitungHargaTotal(), 2, ',', '.') . "\n\n";
    }
}