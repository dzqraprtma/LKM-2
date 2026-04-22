from ulangan.oop.sistem_kasir import Produk, Keranjang

p1 = Produk("Kopi Kenangan", 25000, 10)
p2 = Produk("Susu UHT", 18000, 5)
p3 = Produk("Keyboard Gaming", 250000, 3)

keranjang_saya = Keranjang(member=True)

keranjang_saya.tambah_produk(p1, 2)
keranjang_saya.tambah_produk(p2, 1)
keranjang_saya.tambah_produk(p3, 1)

keranjang_saya.hapus_produk("Susu UHT")

keranjang_saya.bayar (4000000)

keranjang_saya.cetak_struk()