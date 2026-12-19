from seans import Seans

s = Seans(1, "2026-12-26", "10:00", 5, "Elif Kaya", dolu_sayisi=3)
print("Boş yer:", s.bos_yer(), "| Dolu mu:", s.dolu_mu())

for deneme in [0, 2]:
    try:
        s.kontenjan = deneme
    except ValueError as hata:
        print(deneme, "->", hata)