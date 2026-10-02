public class Penumpang {
    // Encapsulation: Atribut privat menyimpan identitas penumpang
    private String nama;
    private String nomorPaspor;
    private String nomorTelepon;

    // Konstruktor inisialisasi data penumpang
    public Penumpang(String nama, String nomorPaspor, String nomorTelepon) {
        this.nama = nama;
        this.nomorPaspor = nomorPaspor;
        this.nomorTelepon = nomorTelepon;
    }

    // Getter dan Setter Nama
    public String getNama() { return nama; }
    public void setNama(String nama) { this.nama = nama; }

    // Getter dan Setter Nomor Paspor
    public String getNomorPaspor() { return nomorPaspor; }
    public void setNomorPaspor(String paspor) { this.nomorPaspor = paspor; }

    // Getter dan Setter Nomor Telepon
    public String getNomorTelepon() { return nomorTelepon; }
    public void setNomorTelepon(String hp) { this.nomorTelepon = hp; }

    // Method mencetak data penumpang
    public void cetakInfo() {
        System.out.println("    - Nama Penumpang  : " + nama);
        System.out.println("    - Nomor Paspor    : " + nomorPaspor);
        System.out.println("    - Nomor Telepon   : " + nomorTelepon);
    }
}