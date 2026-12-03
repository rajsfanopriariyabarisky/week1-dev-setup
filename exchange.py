# Program konversi mata uang IDR <-> KRW dengan pilihan menu

print("=== Kalkulator Kurs IDR & KRW ===")
print("1. IDR ke KRW")
print("2. KRW ke IDR")
choice = input("Pilih mode (1/2): ")

if choice == "1":
    idr_amount = float(input("Masukkan jumlah uang dalam IDR: "))
    exchange_rate = float(input("Masukkan kurs (1 IDR = ? KRW, contoh 0.087): "))
    krw_amount = idr_amount * exchange_rate
    print(f"Hasil: {idr_amount:,.2f} IDR = {krw_amount:,.2f} KRW")
elif choice == "2":
    krw_amount = float(input("Masukkan jumlah uang dalam KRW: "))
    exchange_rate = float(input("Masukkan kurs (1 KRW = ? IDR, contoh 11.5): "))
    idr_amount = krw_amount * exchange_rate
    print(f"Hasil: {krw_amount:,.2f} KRW = {idr_amount:,.2f} IDR")
else:
    print("Pilihan tidak valid.")