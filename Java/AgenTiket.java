import java.util.ArrayList;

// Manager Class penampung daftar tiket penerbangan
public class AgenTiket {
    private String namaAgen;
    private ArrayList<TiketPesawat> daftarTiket;

    // Konstruktor agen tiket
    public AgenTiket(String namaAgen) {
        this.namaAgen = namaAgen;
        this.daftarTiket = new ArrayList<>();
    }

    // Getter dan Setter Nama Agen
    public String getNamaAgen() { return namaAgen; }
    public void setNamaAgen(String nama) { this.namaAgen = nama; }

    // Getter Daftar Tiket
    public ArrayList<TiketPesawat> getDaftarTiket() { return daftarTiket; }

    // Method menambah objek tiket ke daftar
    public void tambahTiket(TiketPesawat tiket) {
        daftarTiket.add(tiket);
    }

    // Method menampilkan seluruh transaksi tiket (Penerapan Polymorphism)
    public void tampilkanSemuaTiket() {
        System.out.println("==========================================");
        System.out.println(" DAFTAR TRANSAKSI TIKET - AGEN " + namaAgen.toUpperCase());
        System.out.println("==========================================");
        if (daftarTiket.isEmpty()) {
            System.out.println("[ Belum ada transaksi tiket tersimpan. ]\n");
            return;
        }
        for (int i = 0; i < daftarTiket.size(); i++) {
            System.out.println("--- Tiket ke-" + (i + 1) + " ---");
            daftarTiket.get(i).cetakRincian();
        }
    }
}