// Abstraction: Kelas induk abstrak untuk tiket penerbangan
public abstract class TiketPesawat {
    protected String idTiket;
    protected String kodePenerbangan;
    protected String kotaAsal;
    protected String kotaTujuan;
    protected double hargaDasar;
    protected Penumpang penumpang; // Composition: Mengandung objek Penumpang

    // Konstruktor inisialisasi atribut kelas abstrak
    public TiketPesawat(String idTiket, String kodePenerbangan, String kotaAsal, String kotaTujuan, double hargaDasar, Penumpang penumpang) {
        this.idTiket = idTiket;
        this.kodePenerbangan = kodePenerbangan;
        this.kotaAsal = kotaAsal;
        this.kotaTujuan = kotaTujuan;
        this.hargaDasar = hargaDasar;
        this.penumpang = penumpang;
    }

    // Getter dan Setter ID Tiket
    public String getIdTiket() { return idTiket; }
    public void setIdTiket(String id) { this.idTiket = id; }

    // Getter dan Setter Kode Penerbangan
    public String getKodePenerbangan() { return kodePenerbangan; }
    public void setKodePenerbangan(String kode) { this.kodePenerbangan = kode; }

    // Getter dan Setter Kota Asal
    public String getKotaAsal() { return kotaAsal; }
    public void setKotaAsal(String asal) { this.kotaAsal = asal; }

    // Getter dan Setter Kota Tujuan
    public String getKotaTujuan() { return kotaTujuan; }
    public void setKotaTujuan(String tujuan) { this.kotaTujuan = tujuan; }

    // Getter dan Setter Harga Dasar
    public double getHargaDasar() { return hargaDasar; }
    public void setHargaDasar(double harga) { this.hargaDasar = harga; }

    // Getter dan Setter Objek Penumpang
    public Penumpang getPenumpang() { return penumpang; }
    public void setPenumpang(Penumpang p) { this.penumpang = p; }

    // Method abstrak wajib diisi oleh kelas turunan
    public abstract double hitungHargaTotal();
    public abstract void cetakRincian();
}