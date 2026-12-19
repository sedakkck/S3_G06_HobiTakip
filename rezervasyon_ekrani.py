import sqlite3
from datetime import date
from tkinter import ttk, messagebox

import customtkinter as ctk

from kisi import Katilimci
from rezervasyon import Rezervasyon
from seans import Seans
from atolye_ekrani import (VURGU, VURGU_KOYU, SIL_RENK, SIL_KOYU, GRI, GRI_KOYU,
                           KART, ARKA, YAZI, tablo_stili_ayarla)

DURUM_YAZISI = {"aktif": "Aktif", "iptal": "İptal"}


class RezervasyonEkrani(ctk.CTkFrame):
    def __init__(self, ana, vt):
        super().__init__(ana, fg_color=ARKA)
        self.vt = vt
        self.secili_katilimci_id = None
        self.secili_rezervasyon_id = None
        self.katilimci_adlari = {}
        self.seans_kayitlari = {}
        self.seans_etiketleri = {}
        self.rezervasyon_kayitlari = {}

        tablo_stili_ayarla()
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.katilimci_bolumu_olustur()
        self.rezervasyon_bolumu_olustur()
        self.yenile()

    def yenile(self):
        self.katilimcilari_yenile()
        self.seans_secenekleri_yenile()
        self.rezervasyonlari_yenile()

    def kart_olustur(self, satir, baslik):
        kart = ctk.CTkFrame(self, fg_color=KART, corner_radius=16)
        kart.grid(row=satir, column=0, sticky="nsew", padx=16, pady=(16 if satir == 0 else 8, 8))
        kart.grid_columnconfigure(1, weight=1)
        kart.grid_rowconfigure(1, weight=1)
        ctk.CTkLabel(kart, text=baslik, font=("Segoe UI", 18, "bold"),
                     text_color=YAZI).grid(row=0, column=0, columnspan=2, sticky="w", padx=20, pady=(14, 6))
        return kart

    def etiket(self, form, sira, metin):
        ctk.CTkLabel(form, text=metin, text_color=YAZI, anchor="w").grid(
            row=sira, column=0, sticky="w", pady=(4, 0))

    def etiketli_kutu(self, form, sira, metin, ornek=""):
        self.etiket(form, sira * 2, metin)
        kutu = ctk.CTkEntry(form, placeholder_text=ornek, width=230, corner_radius=10)
        kutu.grid(row=sira * 2 + 1, column=0, sticky="ew")
        return kutu

    def secim_kutusu(self, form, sira, metin):
        self.etiket(form, sira * 2, metin)
        kutu = ctk.CTkComboBox(form, values=[], width=230, corner_radius=10, state="readonly",
                               button_color=VURGU, button_hover_color=VURGU_KOYU)
        kutu.grid(row=sira * 2 + 1, column=0, sticky="ew")
        return kutu

    def buton_satiri(self, form, sira, butonlar):
        renkler = {"ana": (VURGU, VURGU_KOYU), "sil": (SIL_RENK, SIL_KOYU), "gri": (GRI, GRI_KOYU)}
        cerceve = ctk.CTkFrame(form, fg_color="transparent")
        cerceve.grid(row=sira, column=0, sticky="ew", pady=(14, 0))
        cerceve.grid_columnconfigure((0, 1), weight=1)
        for i, (metin, komut, tur) in enumerate(butonlar):
            renk, koyu = renkler[tur]
            ctk.CTkButton(cerceve, text=metin, command=komut, fg_color=renk, hover_color=koyu,
                          corner_radius=10).grid(row=i // 2, column=i % 2, pady=3, sticky="ew",
                                                 padx=(0, 4) if i % 2 == 0 else (4, 0))

    def tablo_olustur(self, kart, sutunlar, genislikler):
        cerceve = ctk.CTkFrame(kart, fg_color=KART)
        cerceve.grid(row=1, column=1, sticky="nsew", padx=(10, 20), pady=(0, 18))
        cerceve.grid_columnconfigure(0, weight=1)
        cerceve.grid_rowconfigure(0, weight=1)
        tablo = ttk.Treeview(cerceve, columns=sutunlar, show="headings", selectmode="browse")
        for sutun, genislik in zip(sutunlar, genislikler):
            tablo.heading(sutun, text=sutun)
            tablo.column(sutun, width=genislik, anchor="center" if genislik < 100 else "w")
        kaydirma = ttk.Scrollbar(cerceve, orient="vertical", command=tablo.yview)
        tablo.configure(yscrollcommand=kaydirma.set)
        tablo.grid(row=0, column=0, sticky="nsew")
        kaydirma.grid(row=0, column=1, sticky="ns")
        return tablo

    def kutuyu_doldur(self, kutu, deger):
        kutu.delete(0, "end")
        kutu.insert(0, deger)

    def secimden_id(self, kutu, uyari):
        secim = kutu.get()
        if " - " not in secim:
            raise ValueError(uyari)
        return int(secim.split(" - ")[0])

    def hata_goster(self, hata):
        if isinstance(hata, ValueError):
            messagebox.showwarning("Geçersiz giriş", str(hata))
        elif isinstance(hata, sqlite3.IntegrityError):
            messagebox.showwarning("Kayıt yapılamadı",
                                   "Bu kayıt veri tabanı kurallarıyla çakışıyor.\n"
                                   "Aynı katılımcı aynı seansa ikinci kez yazılamaz.\n"
                                   "İptal edilmiş bir kaydı varsa önce o kaydı silin.")
        else:
            messagebox.showerror("İşlem yapılamadı", f"Beklenmeyen bir hata oluştu:\n{hata}")

    def katilimci_bolumu_olustur(self):
        kart = self.kart_olustur(0, "👥  Katılımcılar")
        form = ctk.CTkFrame(kart, fg_color="transparent")
        form.grid(row=1, column=0, sticky="n", padx=(20, 10), pady=(0, 18))

        self.katilimci_ad = self.etiketli_kutu(form, 0, "Ad", "örn. Ayşe")
        self.katilimci_soyad = self.etiketli_kutu(form, 1, "Soyad", "örn. Yılmaz")
        self.katilimci_telefon = self.etiketli_kutu(form, 2, "Telefon", "05321234567")
        self.katilimci_eposta = self.etiketli_kutu(form, 3, "E-posta", "isteğe bağlı")
        self.buton_satiri(form, 8, [("Ekle", self.katilimci_ekle, "ana"),
                                    ("Güncelle", self.katilimci_guncelle, "ana"),
                                    ("Sil", self.katilimci_sil, "sil"),
                                    ("Temizle", self.katilimci_formu_temizle, "gri")])

        self.katilimci_tablo = self.tablo_olustur(kart, ("ID", "Ad", "Soyad", "Telefon", "E-posta"),
                                                  (50, 140, 140, 130, 220))
        self.katilimci_tablo.bind("<<TreeviewSelect>>", self.katilimci_secildi)

    def katilimci_formdan_oku(self):
        return Katilimci(self.katilimci_ad.get().strip(), self.katilimci_soyad.get().strip(),
                         self.katilimci_telefon.get().strip(), self.katilimci_eposta.get().strip(),
                         self.secili_katilimci_id)

    def katilimci_ekle(self):
        try:
            katilimci = self.katilimci_formdan_oku()
            katilimci.id = None
            self.vt.katilimci_ekle(katilimci)
        except Exception as hata:
            self.hata_goster(hata)
            return
        self.katilimci_formu_temizle()
        self.yenile()

    def katilimci_guncelle(self):
        if self.secili_katilimci_id is None:
            messagebox.showinfo("Seçim yok", "Güncellemek için tablodan bir katılımcı seçin.")
            return
        try:
            self.vt.katilimci_guncelle(self.katilimci_formdan_oku())
        except Exception as hata:
            self.hata_goster(hata)
            return
        self.yenile()

    def katilimci_sil(self):
        if self.secili_katilimci_id is None:
            messagebox.showinfo("Seçim yok", "Silmek için tablodan bir katılımcı seçin.")
            return
        if not messagebox.askyesno("Silme onayı", "Bu katılımcıyı silmek istiyor musunuz?\n"
                                   "Katılımcının tüm rezervasyonları da silinecek."):
            return
        try:
            self.vt.katilimci_sil(self.secili_katilimci_id)
        except Exception as hata:
            self.hata_goster(hata)
            return
        self.katilimci_formu_temizle()
        self.yenile()

    def katilimci_secildi(self, _olay=None):
        secim = self.katilimci_tablo.selection()
        if not secim:
            return
        id_, ad, soyad, telefon, eposta = self.katilimci_tablo.item(secim[0], "values")
        self.secili_katilimci_id = int(id_)
        for kutu, deger in ((self.katilimci_ad, ad), (self.katilimci_soyad, soyad),
                            (self.katilimci_telefon, telefon), (self.katilimci_eposta, eposta)):
            self.kutuyu_doldur(kutu, deger)

    def katilimci_formu_temizle(self):
        self.secili_katilimci_id = None
        for kutu in (self.katilimci_ad, self.katilimci_soyad, self.katilimci_telefon, self.katilimci_eposta):
            kutu.delete(0, "end")
        self.katilimci_tablo.selection_remove(self.katilimci_tablo.selection())
        self.focus()

    def katilimcilari_yenile(self):
        self.katilimci_tablo.delete(*self.katilimci_tablo.get_children())
        self.katilimci_adlari = {}
        for id_, ad, soyad, telefon, eposta in self.vt.katilimcilari_getir():
            katilimci = Katilimci(ad, soyad, telefon, eposta or "", id_)
            self.katilimci_adlari[id_] = katilimci.tam_ad()
            self.katilimci_tablo.insert("", "end", values=(id_, ad, soyad, telefon, eposta or ""))

        secenekler = [f"{id_} - {ad}" for id_, ad in self.katilimci_adlari.items()]
        self.rez_katilimci.configure(values=secenekler or ["Önce katılımcı ekleyin"])
        if self.rez_katilimci.get() not in secenekler:
            self.rez_katilimci.set(secenekler[0] if secenekler else "Önce katılımcı ekleyin")

    def rezervasyon_bolumu_olustur(self):
        kart = self.kart_olustur(1, "📝  Rezervasyonlar")
        form = ctk.CTkFrame(kart, fg_color="transparent")
        form.grid(row=1, column=0, sticky="n", padx=(20, 10), pady=(0, 18))

        self.rez_seans = self.secim_kutusu(form, 0, "Seans")
        self.rez_seans.configure(command=self.seans_bilgisi_goster)
        self.rez_katilimci = self.secim_kutusu(form, 1, "Katılımcı")
        self.seans_bilgi = ctk.CTkLabel(form, text="", text_color=YAZI, anchor="w",
                                        font=("Segoe UI", 12, "bold"))
        self.seans_bilgi.grid(row=4, column=0, sticky="w", pady=(8, 0))
        self.buton_satiri(form, 6, [("Rezervasyon Yap", self.rezervasyon_yap, "ana"),
                                    ("İptal Et", self.rezervasyon_iptal_et, "ana"),
                                    ("Sil", self.rezervasyon_sil, "sil"),
                                    ("Temizle", self.rezervasyon_formu_temizle, "gri")])

        self.rezervasyon_tablo = self.tablo_olustur(
            kart, ("ID", "Atölye", "Tarih", "Saat", "Katılımcı", "Kayıt Tarihi", "Durum"),
            (50, 140, 95, 65, 150, 100, 75))
        self.rezervasyon_tablo.tag_configure("iptal", foreground=GRI_KOYU)
        self.rezervasyon_tablo.bind("<<TreeviewSelect>>", self.rezervasyon_secildi)

    def seans_nesnesi(self, seans_id):
        atolye_id, tarih, saat, kontenjan, egitmen = self.seans_kayitlari[seans_id]
        return Seans(atolye_id, tarih, saat, kontenjan, egitmen, seans_id,
                     self.vt.dolu_sayisi_getir(seans_id))

    def seans_bilgisi_goster(self, _secim=None):
        if " - " not in self.rez_seans.get():
            self.seans_bilgi.configure(text="")
            return
        seans = self.seans_nesnesi(self.secimden_id(self.rez_seans, ""))
        if seans.dolu_mu():
            self.seans_bilgi.configure(text="Bu seans dolu", text_color=SIL_RENK)
        else:
            self.seans_bilgi.configure(text=f"Boş yer: {seans.bos_yer()} / {seans.kontenjan}",
                                       text_color=YAZI)

    def seans_secenekleri_yenile(self):
        atolye_adlari = {id_: ad for id_, ad, _kategori, _aciklama in self.vt.atolyeleri_getir()}
        self.seans_kayitlari = {}
        self.seans_etiketleri = {}
        for id_, atolye_id, tarih, saat, kontenjan, egitmen in self.vt.seanslari_getir():
            self.seans_kayitlari[id_] = (atolye_id, tarih, saat, kontenjan, egitmen)
            self.seans_etiketleri[id_] = f"{id_} - {atolye_adlari.get(atolye_id, '?')} | {tarih} {saat}"

        secenekler = list(self.seans_etiketleri.values())
        self.rez_seans.configure(values=secenekler or ["Önce seans ekleyin"])
        if self.rez_seans.get() not in secenekler:
            self.rez_seans.set(secenekler[0] if secenekler else "Önce seans ekleyin")
        self.seans_bilgisi_goster()

    def rezervasyon_yap(self):
        try:
            seans_id = self.secimden_id(self.rez_seans, "Lütfen bir seans seçin.")
            katilimci_id = self.secimden_id(self.rez_katilimci, "Lütfen bir katılımcı seçin.")
            rezervasyon = Rezervasyon(seans_id, katilimci_id, date.today().isoformat())
            rezervasyon.kontenjan_kontrol(self.seans_nesnesi(seans_id))
            self.vt.rezervasyon_ekle(rezervasyon)
        except Exception as hata:
            self.hata_goster(hata)
            self.seans_bilgisi_goster()
            return
        self.rezervasyon_formu_temizle()
        self.rezervasyonlari_yenile()
        self.seans_bilgisi_goster()

    def secili_rezervasyon(self):
        seans_id, katilimci_id, tarih, durum = self.rezervasyon_kayitlari[self.secili_rezervasyon_id]
        return Rezervasyon(seans_id, katilimci_id, tarih, durum, self.secili_rezervasyon_id)

    def rezervasyon_iptal_et(self):
        if self.secili_rezervasyon_id is None:
            messagebox.showinfo("Seçim yok", "İptal etmek için tablodan bir rezervasyon seçin.")
            return
        if not messagebox.askyesno("İptal onayı", "Bu rezervasyonu iptal etmek istiyor musunuz?"):
            return
        try:
            rezervasyon = self.secili_rezervasyon()
            rezervasyon.iptal_et()
            self.vt.rezervasyon_guncelle(rezervasyon)
        except Exception as hata:
            self.hata_goster(hata)
            return
        self.rezervasyonlari_yenile()
        self.seans_bilgisi_goster()

    def rezervasyon_sil(self):
        if self.secili_rezervasyon_id is None:
            messagebox.showinfo("Seçim yok", "Silmek için tablodan bir rezervasyon seçin.")
            return
        if not messagebox.askyesno("Silme onayı", "Bu rezervasyon kaydını silmek istiyor musunuz?"):
            return
        try:
            self.vt.rezervasyon_sil(self.secili_rezervasyon_id)
        except Exception as hata:
            self.hata_goster(hata)
            return
        self.rezervasyon_formu_temizle()
        self.rezervasyonlari_yenile()
        self.seans_bilgisi_goster()

    def rezervasyon_secildi(self, _olay=None):
        secim = self.rezervasyon_tablo.selection()
        if not secim:
            return
        self.secili_rezervasyon_id = int(self.rezervasyon_tablo.item(secim[0], "values")[0])
        seans_id, katilimci_id, _tarih, _durum = self.rezervasyon_kayitlari[self.secili_rezervasyon_id]
        if seans_id in self.seans_etiketleri:
            self.rez_seans.set(self.seans_etiketleri[seans_id])
        if katilimci_id in self.katilimci_adlari:
            self.rez_katilimci.set(f"{katilimci_id} - {self.katilimci_adlari[katilimci_id]}")
        self.seans_bilgisi_goster()

    def rezervasyon_formu_temizle(self):
        self.secili_rezervasyon_id = None
        self.rezervasyon_tablo.selection_remove(self.rezervasyon_tablo.selection())
        self.focus()

    def rezervasyonlari_yenile(self):
        self.rezervasyon_tablo.delete(*self.rezervasyon_tablo.get_children())
        self.rezervasyon_kayitlari = {}
        atolye_adlari = {id_: ad for id_, ad, _kategori, _aciklama in self.vt.atolyeleri_getir()}
        for id_, seans_id, katilimci_id, tarih, durum in self.vt.rezervasyonlari_getir():
            self.rezervasyon_kayitlari[id_] = (seans_id, katilimci_id, tarih, durum)
            atolye_id, seans_tarih, seans_saat, _kontenjan, _egitmen = self.seans_kayitlari.get(
                seans_id, (None, "?", "?", 0, ""))
            self.rezervasyon_tablo.insert("", "end", tags=("iptal",) if durum == "iptal" else (), values=(
                id_, atolye_adlari.get(atolye_id, "?"), seans_tarih, seans_saat,
                self.katilimci_adlari.get(katilimci_id, "?"), tarih, DURUM_YAZISI.get(durum, durum)))


if __name__ == "__main__":
    from veritabani import VeriTabani

    ctk.set_appearance_mode("light")
    pencere = ctk.CTk()
    pencere.title("Hobi Takip — Katılımcı ve Rezervasyon")
    pencere.geometry("1100x800")
    pencere.configure(fg_color=ARKA)
    vt = VeriTabani()
    RezervasyonEkrani(pencere, vt).pack(fill="both", expand=True)
    pencere.mainloop()
    vt.kapat()
