
# Nama  : La Ode Muh. Farhan
# NIM   : 22615080

nama = input("Masukkan nama  : ")
nim = input("Masukkan NIM   : ")
kelas = input("Masukkan kelas : ")
nama = nama.strip().title()
kelas = kelas.strip().upper()
kode = kelas + "-" + nim[-3:]
print("\n===== KARTU PESERTA PRAKTIKUM =====")
print(f"{'Nama':<15}: {nama}")
print(f"{'NIM':<15}: {nim}")
print(f"{'Kelas':<15}: {kelas}")
print(f"{'Kode Peserta':<15}: {kode}")
