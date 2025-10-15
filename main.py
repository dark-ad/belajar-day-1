nama_barang = str(input("Masukan nama barang: "))
harga = float(input("Masukkan harga barang: "))
jumlah = int(input("Masukkan jumlah barang: "))

total = harga * jumlah

if jumlah > 10:
    total *= 0.9  # diskon 10%

print("Total harga adalah:", round(total, 2), "dari produk", nama_barang)