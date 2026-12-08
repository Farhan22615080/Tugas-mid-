# Nama  : La Ode Muh. Farhan
# NIM   : 22615080

peserta_awal = ["Ayu", "Budi", "Citra"]
peserta_baru = "Dinda"
nama_file = "peserta_praktikum.txt"
teks_awal = "\n".join(peserta_awal) + "\n"
with open(nama_file, "w", encoding="utf-8") as file:
    file.write(teks_awal)
with open(nama_file, "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")
with open(nama_file, "r", encoding="utf-8") as file:
    isi_file = file.read()
print("===== ISI ARSIP PESERTA PRAKTIKUM =====")
print(isi_file, end="")
