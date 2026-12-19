class Malzeme:
    def __init__(self, atolye_id, ad, stok, birim, kritik_seviye, id=None):
        if stok < 0:
            raise ValueError("Stok negatif olamaz!")
        self.__stok = stok
        self.atolye_id = atolye_id
        self.ad = ad
        self.birim = birim
        self.kritik_seviye = kritik_seviye
        self.id = id

    @property
    def ad(self):
        return self.__ad

    @ad.setter
    def ad(self, deger):
        if deger.strip() == "":
            raise ValueError("Malzeme adı boş olamaz!")
        self.__ad = deger

    @property
    def stok(self):
        return self.__stok

    def stok_ekle(self, miktar):
        if miktar <= 0:
            raise ValueError("Miktar 0'dan büyük olmalıdır!")
        self.__stok = self.__stok + miktar

    def stok_dus(self, miktar):
        if miktar <= 0:
            raise ValueError("Miktar 0'dan büyük olmalıdır!")
        if miktar > self.__stok:
            raise ValueError("Yetersiz stok! En fazla " + str(self.__stok) + " düşülebilir.")
        self.__stok = self.__stok - miktar

    def kritik_mi(self):
        return self.__stok <= self.kritik_seviye
