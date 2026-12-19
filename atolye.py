class Atolye:
    def __init__(self, ad, kategori, aciklama, id=None):
        self.id = id
        self.ad = ad
        self.kategori = kategori
        self.aciklama = aciklama

    @property
    def ad(self):
        return self.__ad

    @ad.setter
    def ad(self, deger):
        if deger.strip() == "":
            raise ValueError("Atölye adı boş olamaz!")
        self.__ad = deger

    def bilgi(self):
        return f"{self.ad} ({self.kategori}) - {self.aciklama}"