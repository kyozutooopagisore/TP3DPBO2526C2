<?php

require_once 'Penumpang.php';

// Kelas Abstrak TiketPesawat sebagai dasar semua jenis tiket (Penerapan Abstraction)
abstract class TiketPesawat {
    protected string $idTiket;
    protected string $kodePenerbangan;
    protected string $kotaAsal;
    protected string $kotaTujuan;
    protected float $hargaDasar;
    protected Penumpang $penumpang; // Relasi Composition: Menampung objek Penumpang

    // Konstruktor kelas abstrak
    public function __construct(string $idTiket, string $kode, string $asal, string $tujuan, float $harga, Penumpang $penumpang) {
        $this->idTiket = $idTiket;
        $this->kodePenerbangan = $kode;
        $this->kotaAsal = $asal;
        $this->kotaTujuan = $tujuan;
        $this->hargaDasar = $harga;
        $this->penumpang = $penumpang;
    }

    // Getter dan Setter TiketPesawat
    public function getIdTiket(): string { return $this->idTiket; }
    public function setIdTiket(string $id): void { $this->idTiket = $id; }

    public function getKodePenerbangan(): string { return $this->kodePenerbangan; }
    public function setKodePenerbangan(string $kode): void { $this->kodePenerbangan = $kode; }

    public function getKotaAsal(): string { return $this->kotaAsal; }
    public function setKotaAsal(string $asal): void { $this->kotaAsal = $asal; }

    public function getKotaTujuan(): string { return $this->kotaTujuan; }
    public function setKotaTujuan(string $tujuan): void { $this->kotaTujuan = $tujuan; }

    public function getHargaDasar(): float { return $this->hargaDasar; }
    public function setHargaDasar(float $harga): void { $this->hargaDasar = $harga; }

    public function getPenumpang(): Penumpang { return $this->penumpang; }
    public function setPenumpang(Penumpang $p): void { $this->penumpang = $p; }

    // Abstract Methods wajib di-override kelas turunan
    abstract public function hitungHargaTotal(): float;
    abstract public function cetakRincian(): void;
}