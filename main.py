shop = []

def menu():
    print("\n", '='*10, "Daftar Menu Shoopng List", "="*10)
    print("1. Lihat Daftar Belanja")
    print("2. Menambahkan Barang Ke Daftar Belanja")
    print("3. Menghapus Barang Belanja")
    print("4. Menghapus Seluruh Barang Belanja")
    print("5. Keluar Dari Daftar Belanja")

while True:
    menu()
    user = input("Pilih menu yang mana (1-5): ")
    if user == "1":
        print("\n", '='*10, "Daftar Menu Shoopng List", "="*10)
        if not shop:
            print("Daftar belanja anda kosong")
        else:
            for index, item in enumerate(shop):
                print(f"{index+1}. {item}")
    elif user == "2":
        item = input("Masukkan barang belanja anda: ").capitalize()
        shop.append(item)
        print(f"{item} telah di masukan ke daftar belanja")
    elif user == "3":
        item = input("Nama barang belanja yang ingin di hapus: ").capitalize()
        if item in shop:
            shop.remove(item)
            print(f"{item} telah di hapus dari daftar belanja")
        else:
            print(f"{item} tidak ada di daftar belanja")
    elif user == "4":
        shop.clear()
        print(f"Semua barang belanja sudah di hapus")
    elif user == "5":
        print("Terimakasih, Selamat berbelanja")
        break
    else:
        print("Pilihan tidak ada, coba lagi")
