class Seans:
    def __init__(self, atolye_id, tarih, saat, kontenjan, egitmen, id=None, dolu_sayisi=0):
        self.dolu_sayisi = dolu_sayisi
        self.kontenjan = kontenjan
        self.atolye_id = atolye_id
        self.tarih = tarih
        self.saat = saat
        self.egitmen = egitmen
        self.id = id

    @property
    def kontenjan(self):
        return self.__kontenjan

    @kontenjan.setter
    def kontenjan(self, deger):
        if deger <= 0:
            raise ValueError("Kontenjan 0'dan büyük olmalıdır!")
        if deger < self.dolu_sayisi:
            raise ValueError("Kontenjan dolu katılımcı sayısının altında olamaz!")
        self.__kontenjan = deger

    @property
    def egitmen(self):
        return self.__egitmen

    @egitmen.setter
    def egitmen(self, deger):
        if deger.strip() == "":
            raise ValueError("Eğitmen adı boş olamaz!")
        self.__egitmen = deger

    def bos_yer(self):
        return self.kontenjan - self.dolu_sayisi

    def dolu_mu(self):
        return self.bos_yer() <= 0