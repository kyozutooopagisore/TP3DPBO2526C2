// Inheritance: Turunan dari TiketPesawat
public class TiketEkonomi extends TiketPesawat {
    private int kuotaBagasi;
    private String nomorKursi;
    private boolean opsiMakanan;

    // Konstruktor menginisialisasi superclass dan fasilitas ekonomi
    public TiketEkonomi(String id, String kode, String asal, String tujuan, double harga, Penumpang p, int bagasi, String kursi, boolean makanan) {
        super(id, kode, asal, tujuan, harga, p);
        this.kuotaBagasi = bagasi;
        this.nomorKursi = kursi;
        this.opsiMakanan = makanan;
    }

    // Getter dan Setter Kuota Bagasi
    public int getKuotaBagasi() { return kuotaBagasi; }
    public void setKuotaBagasi(int bagasi) { this.kuotaBagasi = bagasi; }

    // Getter dan Setter Nomor Kursi
    public String getNomorKursi() { return nomorKursi; }
    public void setNomorKursi(String kursi) { this.nomorKursi = kursi; }

    // Getter dan Setter Opsi Makanan
    public boolean isOpsiMakanan() { return opsiMakanan; }
    public void setOpsiMakanan(boolean opsi) { this.opsiMakanan = opsi; }

    // Polymorphism: Implementasi khusus perhitungan total harga ekonomi
    @Override
    public double hitungHargaTotal() {
        double biayaBagasi = (kuotaBagasi > 20) ? (kuotaBagasi - 20) * 50000 : 0;
        double biayaMakan = opsiMakanan ? 75000 : 0;
        return hargaDasar + biayaBagasi + biayaMakan;
    }

    // Polymorphism: Implementasi pencetakan data tiket ekonomi
    @Override
    public void cetakRincian() {
        System.out.println("=== TIKET EKONOMI ===");
        System.out.println("ID Tiket          : " + idTiket);
        System.out.println("Kode Penerbangan  : " + kodePenerbangan + " (" + kotaAsal + " -> " + kotaTujuan + ")");
        System.out.printf("Harga Dasar       : Rp %,.2f\n", hargaDasar);
        System.out.println("Data Penumpang    :");
        penumpang.cetakInfo();
        System.out.println("Kuota Bagasi      : " + kuotaBagasi + " kg");
        System.out.println("Nomor Kursi       : " + nomorKursi);
        System.out.println("Inflight Meals    : " + (opsiMakanan ? "Ya" : "Tidak"));
        System.out.printf("TOTAL HARGA       : Rp %,.2f\n\n", hitungHargaTotal());
    }
}