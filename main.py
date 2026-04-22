from ulangan.oop.akun_bank import AkunBank

akun1 = AkunBank("123", "Hafidz", 200000)
akun2 = AkunBank("234", "Almira", 500000)


akun1.tarik_tunai(300000)
akun2.transfer(akun1, 200000)
akun1.tarik_tunai(150000)

akun1.cek_saldo()
akun2.cek_saldo()

akun1.lihat_riwayat()
akun1.lihat_riwayat()
