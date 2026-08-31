#Tugas Kelompok

from abc import ABC, abstractmethod

class KamarHotel(ABC):

    def __init__(self, nama_kamar, harga_dasar):
        self.nama_kamar = nama_kamar
        self.__stok = 0
        self.__harga_dasar = harga_dasar

    def get_stok(self):
        return self.__stok

    def get_harga_dasar(self):
        return self.__harga_dasar

    def tambah_stok(self, jumlah):
        if jumlah < 0:
            print(
                f"Gagal update stok {self.nama_kamar}! "
                f"Stok tidak boleh negatif ({jumlah})."
            )
        else:
            self.__stok += jumlah
            print(
                f"Berhasil menambahkan stok {self.nama_kamar}: "
                f"{jumlah} unit."
            )

    @abstractmethod
    def tampilkan_detail(self):
        pass

    @abstractmethod
    def hitung_harga_total(self, jumlah_malam):
        pass

#Kamar Deluxe
class KamarDeluxe(KamarHotel):

    def __init__(self, nama_kamar, harga_dasar, fasilitas):
        super().__init__(nama_kamar, harga_dasar)
        self.fasilitas = fasilitas

    def tampilkan_detail(self):
        pajak = self.get_harga_dasar() * 0.10

        print(
            f"[DELUXE] {self.nama_kamar} | "
            f"Fasilitas: {self.fasilitas}"
        )
        print(
            f"Harga Dasar/Malam: Rp {self.get_harga_dasar():,.0f} | "
            f"Pajak(10%): Rp {pajak:,.0f}"
        )

    def hitung_harga_total(self, jumlah_malam):
        harga_per_malam = self.get_harga_dasar()
        pajak = harga_per_malam * 0.10

        return (harga_per_malam + pajak) * jumlah_malam



#Kamar Standard
class KamarStandard(KamarHotel):

    def __init__(self, nama_kamar, harga_dasar, kapasitas):
        super().__init__(nama_kamar, harga_dasar)
        self.kapasitas = kapasitas

    def tampilkan_detail(self):
        pajak = self.get_harga_dasar() * 0.05

        print(
            f"[STANDARD] {self.nama_kamar} | "
            f"Kapasitas: {self.kapasitas}"
        )
        print(
            f"Harga Dasar/Malam: Rp {self.get_harga_dasar():,.0f} | "
            f"Pajak(5%): Rp {pajak:,.0f}"
        )

    def hitung_harga_total(self, jumlah_malam):
        harga_per_malam = self.get_harga_dasar()
        pajak = harga_per_malam * 0.05

        return (harga_per_malam + pajak) * jumlah_malam

#Proses Pesanan 
def proses_transaksi(daftar_pesanan):

    total_tagihan = 0

    print("\n--- STRUK PEMESANAN ---")

    for nomor, pesanan in enumerate(daftar_pesanan, start=1):

        kamar = pesanan["kamar"]
        jumlah_malam = pesanan["malam"]

        kamar.tampilkan_detail()

        subtotal = kamar.hitung_harga_total(jumlah_malam)

        print(
            f"Menginap: {jumlah_malam} malam | "
            f"Subtotal: Rp {subtotal:,.0f}"
        )

        print()

        total_tagihan += subtotal

    print("----------------------------------------")
    print(f"TOTAL TAGIHAN: Rp {total_tagihan:,.0f}")
    print("----------------------------------------")

#Program Utama
print("--- SETUP DATA KAMAR ---")

#Admin membuat kamar
deluxe = KamarDeluxe(
    "Kamar Deluxe Sea View",
    1_500_000,
    "Private Pool"
)

standard = KamarStandard(
    "Kamar Standard Superior",
    500_000,
    "2 Orang"
)

#Stok
deluxe.tambah_stok(10)

#Stok Negatif 
standard.tambah_stok(-5)

#Stok Yang Benar
standard.tambah_stok(20)



#Data pesanan 
daftar_pesanan = [
    {
        "kamar": deluxe,
        "malam": 2
    },
    {
        "kamar": standard,
        "malam": 1
    }
]


proses_transaksi(daftar_pesanan)
