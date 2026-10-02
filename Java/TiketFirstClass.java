// Inheritance: Turunan dari TiketPesawat
public class TiketFirstClass extends TiketPesawat {
    private boolean layananLimo;
    private String nomorSuite;
    private boolean layananButler;

    // Konstruktor
    public TiketFirstClass(String id, String kode, String asal, String tujuan, double harga, Penumpang p, boolean limo, String suite, boolean butler) {
        super(id, kode, asal, tujuan, harga, p);
        this.layananLimo = limo;
        this.nomorSuite = suite;
        this.layananButler = butler;
    }

    // Getter dan Setter Layanan Limosin
    public boolean isLayananLimo() { return layananLimo; }
    public void setLayananLimo(boolean limo) { this.layananLimo = limo; }

    // Getter dan Setter Nomor Suite
    public String getNomorSuite() { return nomorSuite; }
    public void setNomorSuite(String suite) { this.nomorSuite = suite; }

    // Getter dan Setter Layanan Butler
    public boolean isLayananButler() { return layananButler; }
    public void setLayananButler(boolean butler) { this.layananButler = butler; }

    // Polymorphism: Override perhitungan total harga first class
    @Override
    public double hitungHargaTotal() {
        double biayaLimo = layananLimo ? 1000000 : 0;
        double biayaButler = layananButler ? 1500000 : 0;
        return hargaDasar + biayaLimo + biayaButler + 2000000;
    }

    // Polymorphism: Override cetak rincian first class
    @Override
    public void cetakRincian() {
        System.out.println("=== TIKET FIRST CLASS ===");
        System.out.println("ID Tiket          : " + idTiket);
        System.out.println("Kode Penerbangan  : " + kodePenerbangan + " (" + kotaAsal + " -> " + kotaTujuan + ")");
        System.out.printf("Harga Dasar       : Rp %,.2f\n", hargaDasar);
        System.out.println("Data Penumpang    :");
        penumpang.cetakInfo();
        System.out.println("Layanan Limosin   : " + (layananLimo ? "Ya" : "Tidak"));
        System.out.println("Nomor Private Suite: " + nomorSuite);
        System.out.println("Personal Butler   : " + (layananButler ? "Ya" : "Tidak"));
        System.out.printf("TOTAL HARGA       : Rp %,.2f\n\n", hitungHargaTotal());
    }
}