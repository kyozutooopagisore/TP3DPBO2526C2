// Inheritance: Turunan dari TiketPesawat
public class TiketBisnis extends TiketPesawat {
    private boolean aksesLounge;
    private String nomorKursi;
    private String menuGourmet;

    // Konstruktor
    public TiketBisnis(String id, String kode, String asal, String tujuan, double harga, Penumpang p, boolean lounge, String kursi, String menu) {
        super(id, kode, asal, tujuan, harga, p);
        this.aksesLounge = lounge;
        this.nomorKursi = kursi;
        this.menuGourmet = menu;
    }

    // Getter dan Setter Akses Lounge
    public boolean isAksesLounge() { return aksesLounge; }
    public void setAksesLounge(boolean akses) { this.aksesLounge = akses; }

    // Getter dan Setter Nomor Kursi
    public String getNomorKursi() { return nomorKursi; }
    public void setNomorKursi(String kursi) { this.nomorKursi = kursi; }

    // Getter dan Setter Menu Gourmet
    public String getMenuGourmet() { return menuGourmet; }
    public void setMenuGourmet(String menu) { this.menuGourmet = menu; }

    // Polymorphism: Override perhitungan total harga tiket bisnis
    @Override
    public double hitungHargaTotal() {
        double biayaLounge = aksesLounge ? 500000 : 0;
        return hargaDasar + biayaLounge + 300000;
    }

    // Polymorphism: Override cetak rincian tiket bisnis
    @Override
    public void cetakRincian() {
        System.out.println("=== TIKET BISNIS ===");
        System.out.println("ID Tiket          : " + idTiket);
        System.out.println("Kode Penerbangan  : " + kodePenerbangan + " (" + kotaAsal + " -> " + kotaTujuan + ")");
        System.out.printf("Harga Dasar       : Rp %,.2f\n", hargaDasar);
        System.out.println("Data Penumpang    :");
        penumpang.cetakInfo();
        System.out.println("Akses Lounge VIP  : " + (aksesLounge ? "Ya" : "Tidak"));
        System.out.println("Nomor Kursi       : " + nomorKursi);
        System.out.println("Menu Gourmet      : " + menuGourmet);
        System.out.printf("TOTAL HARGA       : Rp %,.2f\n\n", hitungHargaTotal());
    }
}