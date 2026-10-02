<?php

require_once 'Penumpang.php';
require_once 'TiketEkonomi.php';
require_once 'TiketBisnis.php';
require_once 'TiketFirstClass.php';
require_once 'AgenTiket.php';

// Instansiasi objek agen utama
$agen = new AgenTiket("Garuda Travel Agency");

// 1. Menampilkan data tiket sebelum penambahan dilakukan (Syarat TP3)
echo ">>> DOKUMENTASI DATA SEBELUM DITAMBAHKAN <<<\n";
$agen->tampilkanSemuaTiket();

// Instansiasi objek-objek penumpang
$p1 = new Penumpang("Budi Santoso", "A1234567", "08123456789");
$p2 = new Penumpang("Siti Nurhaliza", "B9876543", "08987654321");
$p3 = new Penumpang("Dedi Wijaya", "C5554443", "08555444333");

// Penambahan data tiket secara statis (Syarat TP3)
$agen->tambahTiket(new TiketEkonomi("TKT-001", "GA-310", "Jakarta", "Bali", 1500000.0, $p1, 25, "24A", true));
$agen->tambahTiket(new TiketBisnis("TKT-002", "GA-420", "Jakarta", "Singapore", 4500000.0, $p2, true, "05B", "Wagyu Steak"));
$agen->tambahTiket(new TiketFirstClass("TKT-003", "GA-880", "Jakarta", "Tokyo", 12000000.0, $p3, true, "Suite-01", true));

// 2. Menampilkan data tiket sesudah penambahan dilakukan (Syarat TP3)
echo ">>> DOKUMENTASI DATA SESUDAH DITAMBAHKAN <<<\n";
$agen->tampilkanSemuaTiket();