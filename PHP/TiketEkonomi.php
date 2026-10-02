<?php

require_once 'TiketPesawat.php';

// Kelas TiketEkonomi turunan dari TiketPesawat (Penerapan Inheritance)
class TiketEkonomi extends TiketPesawat {
    private int $kuotaBagasi;
    private string $nomorKursi;
    private bool $opsiMakanan;

    // Konstruktor menginisialisasi atribut induk dan spesifik kelas ekonomi
    public function __construct(string $id, string $kode, string $asal, string $tujuan, float $harga, Penumpang $p, int $bagasi, string $kursi, bool $makanan) {
        parent::__construct($id, $kode, $asal, $tujuan, $harga, $p);
        $this->kuotaBagasi = $bagasi;
        $this->nomorKursi = $kursi;
        $this->opsiMakanan = $makanan;
    }

    // Getter dan Setter TiketEkonomi
    public function getKuotaBagasi(): int { return $this->kuotaBagasi; }
    public function setKuotaBagasi(int $bagasi): void { $this->kuotaBagasi = $bagasi; }

    public function getNomorKursi(): string { return $this->nomorKursi; }
    public function setNomorKursi(string $kursi): void { $this->nomorKursi = $kursi; }

    public function isOpsiMakanan(): bool { return $this->opsiMakanan; }
    public function setOpsiMakanan(bool $opsi): void { $this->opsiMakanan = $opsi; }

    // Override kalkulasi harga total tiket ekonomi (Penerapan Polymorphism)
    public function hitungHargaTotal(): float {
        $biayaBagasi = ($this->kuotaBagasi > 20) ? ($this->kuotaBagasi - 20) * 50000 : 0;
        $biayaMakan = $this->opsiMakanan ? 75000 : 0;
        return $this->hargaDasar + $biayaBagasi + $biayaMakan;
    }

    // Override cetak rincian tiket ekonomi secara lengkap (Penerapan Polymorphism)
    public function cetakRincian(): void {
        echo "=== TIKET EKONOMI ===\n";
        echo "ID Tiket          : " . $this->idTiket . "\n";
        echo "Kode Penerbangan  : " . $this->kodePenerbangan . " (" . $this->kotaAsal . " -> " . $this->kotaTujuan . ")\n";
        echo "Harga Dasar       : Rp " . number_format($this->hargaDasar, 2, ',', '.') . "\n";
        echo "Data Penumpang    :\n";
        $this->penumpang->cetakInfo();
        echo "Kuota Bagasi      : " . $this->kuotaBagasi . " kg\n";
        echo "Nomor Kursi       : " . $this->nomorKursi . "\n";
        echo "Inflight Meals    : " . ($this->opsiMakanan ? "Ya" : "Tidak") . "\n";
        echo "TOTAL HARGA       : Rp " . number_format($this->hitungHargaTotal(), 2, ',', '.') . "\n\n";
    }
}