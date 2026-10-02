public class Main {
    public static void main(String[] args) {
        // Inisialisasi agen travel
        AgenTiket agen = new AgenTiket("Garuda Travel Agency");

        // 1. Menampilkan daftar tiket awal saat masih kosong (Syarat TP3)
        System.out.println(">>> DOKUMENTASI DATA SEBELUM DITAMBAHKAN <<<");
        agen.tampilkanSemuaTiket();

        // Inisialisasi objek penumpang
        Penumpang p1 = new Penumpang("Budi Santoso", "A1234567", "08123456789");
        Penumpang p2 = new Penumpang("Siti Nurhaliza", "B9876543", "08987654321");
        Penumpang p3 = new Penumpang("Dedi Wijaya", "C5554443", "08555444333");

        // Menambahkan data tiket secara statis (Syarat TP3)
        agen.tambahTiket(new TiketEkonomi("TKT-001", "GA-310", "Jakarta", "Bali", 1500000.0, p1, 25, "24A", true));
        agen.tambahTiket(new TiketBisnis("TKT-002", "GA-420", "Jakarta", "Singapore", 4500000.0, p2, true, "05B", "Wagyu Steak"));
        agen.tambahTiket(new TiketFirstClass("TKT-003", "GA-880", "Jakarta", "Tokyo", 12000000.0, p3, true, "Suite-01", true));

        // 2. Menampilkan daftar tiket sesudah dilakukan penambahan (Syarat TP3)
        System.out.println(">>> DOKUMENTASI DATA SESUDAH DITAMBAHKAN <<<");
        agen.tampilkanSemuaTiket();
    }
}