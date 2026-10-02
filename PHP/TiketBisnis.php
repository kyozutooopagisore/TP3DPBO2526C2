<?php

require_once 'TiketPesawat.php';

// Kelas TiketBisnis turunan dari TiketPesawat (Penerapan Inheritance)
class TiketBisnis extends TiketPesawat {
    private bool $aksesLounge;
    private string $nomorKursi;
    private string $menuGourmet;

    // Konstruktor menginisialisasi atribut induk dan spesifik kelas bisnis
    public function __construct(string $id, string $kode, string $asal, string $tujuan, float $harga, Penumpang $p, bool $lounge, string $kursi, string $menu) {
        parent::__construct($id, $kode, $asal, $tujuan, $harga, $p);
        $this->aksesLounge = $lounge;
        $this->nomorKursi = $kursi;
        $this->menuGourmet = $menu;
    }

    // Getter dan Setter TiketBisnis
    public function isAksesLounge(): bool { return $this->aksesLounge; }
    public function setAksesLounge(bool $akses): void { $this->aksesLounge = $akses; }

    public function getNomorKursi(): string { return $this->nomorKursi; }
    public function setNomorKursi(string $kursi): void { $this->nomorKursi = $kursi; }

    public function getMenuGourmet(): string { return $this->menuGourmet; }
    public function setMenuGourmet(string $menu): void { $this->menuGourmet = $menu; }

    // Override kalkulasi harga total tiket bisnis (Penerapan Polymorphism)
    public function hitungHargaTotal(): float {
        $biayaLounge = $this->aksesLounge ? 500000 : 0;
        return $this->hargaDasar + $biayaLounge + 300000;
    }

    // Override cetak rincian tiket bisnis secara lengkap (Penerapan Polymorphism)
    public function cetakRincian(): void {
        echo "=== TIKET BISNIS ===\n";
        echo "ID Tiket          : " . $this->idTiket . "\n";
        echo "Kode Penerbangan  : " . $this->kodePenerbangan . " (" . $this->kotaAsal . " -> " . $this->kotaTujuan . ")\n";
        echo "Harga Dasar       : Rp " . number_format($this->hargaDasar, 2, ',', '.') . "\n";
        echo "Data Penumpang    :\n";
        $this->penumpang->cetakInfo();
        echo "Akses Lounge VIP  : " . ($this->aksesLounge ? "Ya" : "Tidak") . "\n";
        echo "Nomor Kursi       : " . $this->nomorKursi . "\n";
        echo "Menu Gourmet      : " . $this->menuGourmet . "\n";
        echo "TOTAL HARGA       : Rp " . number_format($this->hitungHargaTotal(), 2, ',', '.') . "\n\n";
    }
}