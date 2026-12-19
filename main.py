from veritabani import VeriTabani
from atolye import Atolye

vt = VeriTabani()

# Test 1: normal ekleme
vt.atolye_ekle(Atolye("Mum Atölyesi", "El Sanatları", "Soya mumu"))
print(vt.atolyeleri_getir())

# Test 2: boş ad
try:
    Atolye("   ", "Resim", "")
except ValueError as hata:
    print("Hata yakalandı:", hata)