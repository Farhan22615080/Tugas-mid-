
# Nama  : La Ode Muh. Farhan
# NIM   : 22615080

nama_paket = input("Masukkan nama paket  : ")
harga = float(input("Masukkan harga paket : "))
jumlah = int(input("Masukkan jumlah beli : "))
produk = (nama_paket, harga)
subtotal = produk[1] * jumlah
if subtotal >= 150000:
    diskon = 0.10 * subtotal
else:
    diskon = 0
bayar = subtotal - diskon
print("\n========== NOTA PEMBELIAN ==========")
print(f"{'Nama Paket':<20}: {produk[0]:<15}")
print(f"{'Jumlah':<20}: {jumlah:>10}")
print(f"{'Harga':<20}: Rp {harga:>12,.2f}")
print(f"{'Subtotal':<20}: Rp {subtotal:>12,.2f}")
print(f"{'Diskon':<20}: Rp {diskon:>12,.2f}")
print(f"{'Bayar':<20}: Rp {bayar:>12,.2f}")
