# Nama  : La Ode Muh. Farhan
# NIM   : 22615080

data = [
    ("Ayu", 80, 90),
    ("Budi", 75, 85),
    ("Citra", 90, 88)
]
total = 0
print("=" * 48)
print(f"{'Nama':<12}{'Tugas':>10}{'Kuis':>10}{'Nilai Akhir':>16}")
print("-" * 48)
for nama, tugas, kuis in data:
    akhir = (0.60 * tugas) + (0.40 * kuis)
    total += akhir
    print(f"{nama:<12}{tugas:>10.2f}{kuis:>10.2f}{akhir:>16.2f}")
rata = total / len(data)
print("-" * 48)
print(f"{'Rata-rata kelas':<32}{rata:>16.2f}")
print("=" * 48)
