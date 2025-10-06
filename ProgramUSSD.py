# Program Simulasi Layanan USSD (*Kode#)

# Kode USSD yang benar untuk memulai layanan
KODE_USSD_BENAR = "*235#"

def tampilkan_menu():
    """Menampilkan menu layanan."""
    print("\n--- Layanan Informasi & Bantuan ---")
    print("1. Cek Kuota Data")
    print("2. Beli Paket Data")
    print("3. Bantuan Pelanggan")
    print("4. Keluar")
    print("-----------------------------------")
    return input("Masukkan pilihan (1-4): ")

def cek_kuota():
    """Simulasi Cek Kuota Data."""
    print("\n✅ Sisa Kuota Anda: 5.5 GB (Berlaku hingga 30 Okt 2025).")

def beli_paket():
    """Simulasi Beli Paket Data."""
    print("\n--- Pilihan Paket Data ---")
    print("1. Paket Harian (1 GB) - Rp 5.000")
    print("2. Paket Mingguan (7 GB) - Rp 20.000")
    print("3. Paket Bulanan (30 GB) - Rp 60.000")
    pilihan_paket = input("Pilih paket (1/2/3): ")

    if pilihan_paket == '1':
        print("\n⏳ Permintaan Paket Harian sedang diproses...")
        print("✅ Pembelian Paket Harian berhasil! Saldo Anda berkurang Rp 5.000.")
    elif pilihan_paket == '2':
        print("\n⏳ Permintaan Paket Mingguan sedang diproses...")
        print("✅ Pembelian Paket Mingguan berhasil! Saldo Anda berkurang Rp 20.000.")
    elif pilihan_paket == '3':
        print("\n⏳ Permintaan Paket Bulanan sedang diproses...")
        print("✅ Pembelian Paket Bulanan berhasil! Saldo Anda berkurang Rp 60.000.")
    else:
        print("\n❌ Pilihan tidak valid. Kembali ke menu utama.")

def bantuan():
    """Simulasi Bantuan Pelanggan."""
    print("\nAnda telah terhubung dengan layanan Bantuan Pelanggan.")
    print("Mohon tunggu sebentar, kami akan segera melayani Anda.")
    print("☎️ Hubungi Call Center di 235 untuk layanan yang lebih cepat.")

def program_utama():
    """Fungsi utama program."""
    print("Selamat datang di Simulasi Layanan USSD!")

    # Meminta input kode USSD
    input_ussd = input(f"Masukkan kode USSD (Contoh: {KODE_USSD_BENAR}): ")

    # Pengecekan kode USSD
    if input_ussd.strip() == KODE_USSD_BENAR:
        print("\nKode benar. Memuat menu layanan...")
        
        while True:
            pilihan = tampilkan_menu()

            if pilihan == '1':
                cek_kuota()
            elif pilihan == '2':
                beli_paket()
            elif pilihan == '3':
                bantuan()
            elif pilihan == '4':
                print("\nTerima kasih telah menggunakan layanan kami. Sampai jumpa!")
                break # Keluar dari loop
            else:
                print("\n❌ Pilihan tidak valid. Silakan coba lagi.")
    else:
        print("\n❌ Kode USSD salah atau layanan tidak ditemukan. Silakan coba lagi.")

# Menjalankan program utama
if __name__ == "__main__":
    program_utama()