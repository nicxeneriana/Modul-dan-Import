from aritmatika import penjumlahan, perpangkatan, perkalian
from konversi import cm_to_m, m_to_cm
from ubah_bilangan import (
    desimal_to_biner,
    desimal_to_oktal,
    desimal_to_hexadesimal
)

while True:
    print("\n===== MENU UTAMA =====")
    print("1. Aritmatika")
    print("2. Konversi")
    print("3. Ubah Bilangan")
    print("4. Keluar")

    pilihan = input("Pilih menu (1-4): ")

    # MENU ARITMATIKA
    if pilihan == "1":
        print("\n--- Menu Aritmatika ---")
        print("1. Penjumlahan")
        print("2. Perpangkatan")
        print("3. Perkalian")

        sub = input("Pilih operasi: ")

        a = float(input("Masukkan bilangan pertama: "))
        b = float(input("Masukkan bilangan kedua: "))

        if sub == "1":
            print("Hasil =", penjumlahan(a, b))
        elif sub == "2":
            print("Hasil =", perpangkatan(a, b))
        elif sub == "3":
            print("Hasil =", perkalian(a, b))
        else:
            print("Pilihan tidak valid!")

    # MENU KONVERSI
    elif pilihan == "2":
        print("\n--- Menu Konversi ---")
        print("1. CM to M")
        print("2. M to CM")

        sub = input("Pilih konversi: ")
        nilai = float(input("Masukkan nilai: "))

        if sub == "1":
            print("Hasil =", cm_to_m(nilai), "m")
        elif sub == "2":
            print("Hasil =", m_to_cm(nilai), "cm")
        else:
            print("Pilihan tidak valid!")

    # MENU UBAH BILANGAN
    elif pilihan == "3":
        print("\n--- Menu Ubah Bilangan ---")
        print("1. Desimal to Biner")
        print("2. Desimal to Oktal")
        print("3. Desimal to Hexadesimal")

        sub = input("Pilih konversi: ")
        nilai = int(input("Masukkan bilangan desimal: "))

        if sub == "1":
            print("Biner =", desimal_to_biner(nilai))
        elif sub == "2":
            print("Oktal =", desimal_to_oktal(nilai))
        elif sub == "3":
            print("Hexadesimal =", desimal_to_hexadesimal(nilai))
        else:
            print("Pilihan tidak valid!")

    # KELUAR
    elif pilihan == "4":
        print("\nTerima kasih telah menggunakan program.")
        break

    else:
        print("Pilihan tidak valid!")