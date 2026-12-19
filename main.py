from veritabani import VeriTabani
from seans import Seans

vt = VeriTabani()
vt.seans_ekle(Seans(1, "2026-12-26", "10:00", 8, "Elif Kaya"))
print(vt.seanslari_getir())
print("Dolu sayısı:", vt.dolu_sayisi_getir(1))