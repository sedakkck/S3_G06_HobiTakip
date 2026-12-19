from datetime import datetime


def _pozitif_tam_sayi(deger, alan_adi):
    try:
        sayi = int(deger)
    except (TypeError, ValueError):
        raise ValueError(f"Geçerli bir {alan_adi} seçilmelidir.")
    if sayi <= 0:
        raise ValueError(f"Geçerli bir {alan_adi} seçilmelidir.")
    return sayi


class Rezervasyon:
    GECERLI_DURUMLAR = ("aktif", "iptal")

    def __init__(self, seans_id, katilimci_id, tarih=None, durum="aktif", id=None):
        self.id = id
        self.seans_id = seans_id
        self.katilimci_id = katilimci_id
        self.tarih = tarih if tarih is not None else datetime.now().strftime("%Y-%m-%d")
        self.durum = durum

    @property
    def seans_id(self):
        return self.__seans_id

    @seans_id.setter
    def seans_id(self, deger):
        self.__seans_id = _pozitif_tam_sayi(deger, "seans")

    @property
    def katilimci_id(self):
        return self.__katilimci_id

    @katilimci_id.setter
    def katilimci_id(self, deger):
        self.__katilimci_id = _pozitif_tam_sayi(deger, "katılımcı")

    @property
    def tarih(self):
        return self.__tarih

    @tarih.setter
    def tarih(self, deger):
        temiz = str(deger).strip()
        try:
            datetime.strptime(temiz, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Tarih YYYY-AA-GG biçiminde olmalı (örn. 2026-12-26).")
        self.__tarih = temiz

    @property
    def durum(self):
        return self.__durum

    @durum.setter
    def durum(self, deger):
        temiz = str(deger).strip().lower()
        if temiz not in self.GECERLI_DURUMLAR:
            raise ValueError("Durum yalnızca 'aktif' veya 'iptal' olabilir.")
        self.__durum = temiz

    def aktif_mi(self):
        return self.durum == "aktif"

    def kontenjan_kontrol(self, seans):
        if seans.dolu_mu():
            raise ValueError("Bu seansın kontenjanı dolu.")

    def iptal_et(self):
        if not self.aktif_mi():
            raise ValueError("Bu rezervasyon zaten iptal edilmiş.")
        self.durum = "iptal"