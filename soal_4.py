
# Nama  : La Ode Muh. Farhan
# NIM   : 22615080

antrean = ["Andi", "Budi", "Citra"]
nama_baru = "Dinda"
nama_prioritas = "Eko"
antrean.append(nama_baru)
antrean.insert(0, nama_prioritas)
dilayani = antrean.pop(0)
print("===== ANTREAN KONSULTASI =====")
print("Nama yang dilayani :", dilayani)
print("Sisa antrean       :", antrean)
print("Jumlah tersisa     :", len(antrean))
print("Dua nama terdepan  :", antrean[:2])
