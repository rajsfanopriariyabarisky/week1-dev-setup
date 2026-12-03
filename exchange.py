# Program konversi mata uang IDR (Rupiah) ke KRW (Won Korea)

idr_amount = float(input("Masukkan jumlah uang dalam IDR: "))
exchange_rate = float(input("Masukkan kurs saat ini (1 IDR = ? KRW, contoh 0.087): "))

krw_amount = idr_amount * exchange_rate

print(f"{idr_amount:,.2f} IDR = {krw_amount:,.2f} KRW")