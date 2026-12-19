class Kisi:
    def __init__(self, ad, soyad, telefon, id=None):
        self.id = id
        self.ad = ad
        self.soyad = soyad
        self.telefon = telefon

    @property
    def ad(self):
        return self.__ad

    @ad.setter
    def ad(self, deger):
        if type(deger) is not str:
            raise ValueError("Ad metin olmalıdır.")
        temiz = deger.strip()
        if temiz == "":
            raise ValueError("Ad boş olamaz.")
        self.__ad = temiz

    @property
    def soyad(self):
        return self.__soyad

    @soyad.setter
    def soyad(self, deger):
        if type(deger) is not str:
            raise ValueError("Soyad metin olmalıdır.")
        temiz = deger.strip()
        if temiz == "":
            raise ValueError("Soyad boş olamaz.")
        self.__soyad = temiz

    @property
    def telefon(self):
        return self.__telefon

    @telefon.setter
    def telefon(self, deger):
        if type(deger) is not str:
            raise ValueError("Telefon metin olmalıdır.")
        # Boşluk, tire ve parantezleri ayır; kalan metinde rakam dışı karakter varsa reddet.
        temiz = deger.replace(" ", "").replace("-", "").replace("(", "").replace(")", "")
        if not temiz.isdigit():
            raise ValueError("Telefon yalnızca rakam (ve isteğe bağlı boşluk/tire) içermelidir.")
        if len(temiz) not in (10, 11):
            raise ValueError("Telefon 10 veya 11 haneli olmalıdır.")
        self.__telefon = temiz

    def tam_ad(self):
        return self.ad + " " + self.soyad

    def bilgi(self):
        return self.tam_ad() + " (" + self.telefon + ")"


class Katilimci(Kisi):
    def __init__(self, ad, soyad, telefon, eposta="", id=None):
        super().__init__(ad, soyad, telefon, id=id)
        self.eposta = eposta

    @property
    def eposta(self):
        return self.__eposta

    @eposta.setter
    def eposta(self, deger):
        if deger is None:
            temiz = ""
        elif type(deger) is not str:
            raise ValueError("E-posta metin olmalıdır.")
        else:
            temiz = deger.strip()

        if temiz != "":
            parcalar = temiz.split("@")
            if len(parcalar) != 2 or parcalar[0] == "" or "." not in parcalar[1]:
                raise ValueError("Geçerli bir e-posta adresi girin.")
        self.__eposta = temiz

    def bilgi(self):
        if self.eposta != "":
            return "Katılımcı: " + self.tam_ad() + " - " + self.eposta
        return "Katılımcı: " + self.tam_ad()


class Egitmen(Kisi):
    def __init__(self, ad, soyad, telefon, uzmanlik="Genel", id=None):
        super().__init__(ad, soyad, telefon, id=id)
        self.uzmanlik = uzmanlik

    @property
    def uzmanlik(self):
        return self.__uzmanlik

    @uzmanlik.setter
    def uzmanlik(self, deger):
        if type(deger) is not str:
            raise ValueError("Uzmanlık metin olmalıdır.")
        temiz = deger.strip()
        if temiz == "":
            raise ValueError("Uzmanlık alanı boş olamaz.")
        self.__uzmanlik = temiz

    def bilgi(self):
        return "Eğitmen: " + self.tam_ad() + " (" + self.uzmanlik + ")"