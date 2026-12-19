from veritabani import VeriTabani

class DenemeAtolye:
    def __init__(self):
        self.ad = "Seramik"
        self.kategori = "El Sanatları"
        self.aciklama = "Deneme"

vt = VeriTabani()
vt.atolye_ekle(DenemeAtolye())
print(vt.atolyeleri_getir())