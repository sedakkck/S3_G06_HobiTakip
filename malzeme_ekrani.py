"""Malzeme ekranı (GUI katmanı).

Bu dosyada SQL yoktur. Stok kuralları Malzeme sınıfında,
kayıt işlemleri VeriTabani sınıfındadır. Bu ekran yalnızca:
  1. kutulardaki yazıları alır,
  2. Malzeme nesnesi oluşturur (hatalıysa ValueError'ı yakalayıp gösterir),
  3. VeriTabani metodunu çağırır,
  4. tabloyu yeniler.
"""
from tkinter import ttk, messagebox

import customtkinter as ctk

from malzeme import Malzeme
from atolye_ekrani import (VURGU, VURGU_KOYU, SIL_RENK, SIL_KOYU, GRI, GRI_KOYU,
                           KART, ARKA, YAZI, tablo_stili_ayarla)

BIRIMLER = ["adet", "kg", "gr", "lt", "ml", "metre", "paket", "kutu"]


class MalzemeEkrani(ctk.CTkFrame):
    def __init__(self, ana, vt):
        super().__init__(ana, fg_color=ARKA)
        self.vt = vt
        self.secili_malzeme_id = None

        tablo_stili_ayarla()
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.malzeme_bolumu_olustur()
        self.malzemeleri_yenile()

    # ------------------------------------------------------------ yardımcılar
    def etiketli_kutu(self, form, sira, etiket, ornek=""):
        ctk.CTkLabel(form, text=etiket, text_color=YAZI, anchor="w").grid(
            row=sira * 2, column=0, sticky="w", pady=(4, 0))
        kutu = ctk.CTkEntry(form, placeholder_text=ornek, width=230, corner_radius=10)
        kutu.grid(row=sira * 2 + 1, column=0, sticky="ew")
        return kutu

    def buton(self, cerceve, yazi, komut, renk, koyu, satir, sutun):
        ctk.CTkButton(cerceve, text=yazi, command=komut, fg_color=renk, hover_color=koyu,
                      corner_radius=10).grid(row=satir, column=sutun, padx=4, pady=3, sticky="ew")

    def hata_goster(self, hata):
        if isinstance(hata, ValueError):
            messagebox.showwarning("Geçersiz giriş", str(hata))
        else:
            messagebox.showerror("İşlem yapılamadı", f"Beklenmeyen bir hata oluştu:\n{hata}")

    # ================================================================ MALZEME
    def malzeme_bolumu_olustur(self):
        kart = ctk.CTkFrame(self, fg_color=KART, corner_radius=16)
        kart.grid(row=0, column=0, sticky="nsew", padx=16, pady=16)
        kart.grid_columnconfigure(1, weight=1)
        kart.grid_rowconfigure(1, weight=1)
        ctk.CTkLabel(kart, text="📦  Malzemeler", font=("Segoe UI", 18, "bold"),
                     text_color=YAZI).grid(row=0, column=0, columnspan=2, sticky="w", padx=20, pady=(14, 6))

        form = ctk.CTkFrame(kart, fg_color="transparent")
        form.grid(row=1, column=0, sticky="n", padx=(20, 10), pady=(0, 18))

        ctk.CTkLabel(form, text="Atölye", text_color=YAZI, anchor="w").grid(row=0, column=0, sticky="w", pady=(4, 0))
        self.malzeme_atolye = ctk.CTkComboBox(form, values=[], width=230, corner_radius=10, state="readonly",
                                              button_color=VURGU, button_hover_color=VURGU_KOYU)
        self.malzeme_atolye.grid(row=1, column=0, sticky="ew")

        self.malzeme_ad = self.etiketli_kutu(form, 1, "Malzeme adı", "örn. Seramik çamuru")
        self.malzeme_stok = self.etiketli_kutu(form, 2, "Stok", "örn. 25")

        ctk.CTkLabel(form, text="Birim", text_color=YAZI, anchor="w").grid(row=6, column=0, sticky="w", pady=(4, 0))
        self.malzeme_birim = ctk.CTkComboBox(form, values=BIRIMLER, width=230, corner_radius=10,
                                             button_color=VURGU, button_hover_color=VURGU_KOYU)
        self.malzeme_birim.set(BIRIMLER[0])
        self.malzeme_birim.grid(row=7, column=0, sticky="ew")

        self.malzeme_kritik = self.etiketli_kutu(form, 4, "Kritik seviye", "örn. 10")

        butonlar = ctk.CTkFrame(form, fg_color="transparent")
        butonlar.grid(row=10, column=0, sticky="ew", pady=(14, 0))
        butonlar.grid_columnconfigure((0, 1), weight=1)
        self.buton(butonlar, "Ekle", self.malzeme_ekle, VURGU, VURGU_KOYU, 0, 0)
        self.buton(butonlar, "Güncelle", self.malzeme_guncelle, VURGU, VURGU_KOYU, 0, 1)
        self.buton(butonlar, "Sil", self.malzeme_sil, SIL_RENK, SIL_KOYU, 1, 0)
        self.buton(butonlar, "Temizle", self.malzeme_formu_temizle, GRI, GRI_KOYU, 1, 1)

        # Stok hareketi: seçili malzemeye ekleme / düşme
        self.miktar = self.etiketli_kutu(form, 6, "Stok hareketi (miktar)", "örn. 5")
        hareket = ctk.CTkFrame(form, fg_color="transparent")
        hareket.grid(row=14, column=0, sticky="ew", pady=(6, 0))
        hareket.grid_columnconfigure((0, 1), weight=1)
        self.buton(hareket, "Stok Ekle (+)", self.stok_ekle, VURGU, VURGU_KOYU, 0, 0)
        self.buton(hareket, "Stok Düş (−)", self.stok_dus, SIL_RENK, SIL_KOYU, 0, 1)

        # Tablo
        cerceve = ctk.CTkFrame(kart, fg_color=KART)
        cerceve.grid(row=1, column=1, sticky="nsew", padx=(10, 20), pady=(0, 18))
        cerceve.grid_columnconfigure(0, weight=1)
        cerceve.grid_rowconfigure(0, weight=1)
        sutunlar = ("ID", "Atölye", "Malzeme", "Stok", "Birim", "Kritik", "Durum")
        genislikler = (50, 170, 180, 70, 70, 70, 90)
        self.malzeme_tablo = ttk.Treeview(cerceve, columns=sutunlar, show="headings", selectmode="browse")
        for sutun, genislik in zip(sutunlar, genislikler):
            self.malzeme_tablo.heading(sutun, text=sutun)
            self.malzeme_tablo.column(sutun, width=genislik, anchor="center" if genislik < 100 else "w")
        kaydirma = ttk.Scrollbar(cerceve, orient="vertical", command=self.malzeme_tablo.yview)
        self.malzeme_tablo.configure(yscrollcommand=kaydirma.set)
        self.malzeme_tablo.grid(row=0, column=0, sticky="nsew")
        kaydirma.grid(row=0, column=1, sticky="ns")
        self.malzeme_tablo.tag_configure("kritik", foreground=SIL_RENK)
        self.malzeme_tablo.bind("<<TreeviewSelect>>", self.malzeme_secildi)

    def malzeme_formdan_oku(self):
        """Kutulardaki yazıları kontrol eder ve bir Malzeme nesnesi döndürür."""
        secim = self.malzeme_atolye.get()
        if " - " not in secim:
            raise ValueError("Lütfen bir atölye seçin.")
        atolye_id = int(secim.split(" - ")[0])
        try:
            stok = int(self.malzeme_stok.get().strip())
        except ValueError:
            raise ValueError("Stok tam sayı olmalı.")
        try:
            kritik = int(self.malzeme_kritik.get().strip())
        except ValueError:
            raise ValueError("Kritik seviye tam sayı olmalı.")
        return Malzeme(atolye_id, self.malzeme_ad.get(), stok,
                       self.malzeme_birim.get(), kritik, self.secili_malzeme_id)

    def miktar_oku(self):
        try:
            return int(self.miktar.get().strip())
        except ValueError:
            raise ValueError("Miktar tam sayı olmalı.")

    def malzeme_ekle(self):
        try:
            malzeme = self.malzeme_formdan_oku()
            malzeme.id = None
            self.vt.malzeme_ekle(malzeme)
        except Exception as hata:
            self.hata_goster(hata)
            return
        self.malzeme_formu_temizle()
        self.malzemeleri_yenile()

    def malzeme_guncelle(self):
        if self.secili_malzeme_id is None:
            messagebox.showinfo("Seçim yok", "Güncellemek için tablodan bir malzeme seçin.")
            return
        try:
            self.vt.malzeme_guncelle(self.malzeme_formdan_oku())
        except Exception as hata:
            self.hata_goster(hata)
            return
        self.malzemeleri_yenile()

    def malzeme_sil(self):
        if self.secili_malzeme_id is None:
            messagebox.showinfo("Seçim yok", "Silmek için tablodan bir malzeme seçin.")
            return
        if not messagebox.askyesno("Silme onayı", "Bu malzemeyi silmek istiyor musunuz?"):
            return
        try:
            self.vt.malzeme_sil(self.secili_malzeme_id)
        except Exception as hata:
            self.hata_goster(hata)
            return
        self.malzeme_formu_temizle()
        self.malzemeleri_yenile()

    def stok_ekle(self):
        if self.secili_malzeme_id is None:
            messagebox.showinfo("Seçim yok", "Önce tablodan bir malzeme seçin.")
            return
        try:
            malzeme = self.malzeme_formdan_oku()
            malzeme.stok_ekle(self.miktar_oku())
            self.vt.malzeme_guncelle(malzeme)
        except Exception as hata:
            self.hata_goster(hata)
            return
        self.stok_kutusunu_yenile(malzeme)

    def stok_dus(self):
        if self.secili_malzeme_id is None:
            messagebox.showinfo("Seçim yok", "Önce tablodan bir malzeme seçin.")
            return
        try:
            malzeme = self.malzeme_formdan_oku()
            malzeme.stok_dus(self.miktar_oku())  # stok yetmezse Malzeme sınıfı hata verir
            self.vt.malzeme_guncelle(malzeme)
        except Exception as hata:
            self.hata_goster(hata)
            return
        self.stok_kutusunu_yenile(malzeme)

    def stok_kutusunu_yenile(self, malzeme):
        self.malzeme_stok.delete(0, "end")
        self.malzeme_stok.insert(0, str(malzeme.stok))
        self.miktar.delete(0, "end")
        self.malzemeleri_yenile()

    def malzeme_secildi(self, _olay=None):
        secim = self.malzeme_tablo.selection()
        if not secim:
            return
        id_, _atolye, ad, stok, birim, kritik, _durum = self.malzeme_tablo.item(secim[0], "values")
        self.secili_malzeme_id = int(id_)
        atolye_id = self.malzeme_satir_atolye[self.secili_malzeme_id]
        self.malzeme_atolye.set(f"{atolye_id} - {self.atolye_adlari.get(atolye_id, '')}")
        self.malzeme_birim.set(birim)
        for kutu, deger in ((self.malzeme_ad, ad), (self.malzeme_stok, stok), (self.malzeme_kritik, kritik)):
            kutu.delete(0, "end")
            kutu.insert(0, deger)

    def malzeme_formu_temizle(self):
        self.secili_malzeme_id = None
        for kutu in (self.malzeme_ad, self.malzeme_stok, self.malzeme_kritik, self.miktar):
            kutu.delete(0, "end")
        self.malzeme_birim.set(BIRIMLER[0])
        self.malzeme_tablo.selection_remove(self.malzeme_tablo.selection())
        self.focus()

    def malzemeleri_yenile(self):
        # Atölye listesini güncelle (Atölye sekmesinde yeni atölye eklenmiş olabilir)
        self.atolye_adlari = {}
        for id_, ad, kategori, aciklama in self.vt.atolyeleri_getir():
            self.atolye_adlari[id_] = ad
        secenekler = [f"{id_} - {ad}" for id_, ad in self.atolye_adlari.items()]
        self.malzeme_atolye.configure(values=secenekler or ["Önce atölye ekleyin"])
        if self.malzeme_atolye.get() not in secenekler:
            self.malzeme_atolye.set(secenekler[0] if secenekler else "Önce atölye ekleyin")

        self.malzeme_tablo.delete(*self.malzeme_tablo.get_children())
        self.malzeme_satir_atolye = {}
        for id_, atolye_id, ad, stok, birim, kritik in self.vt.malzemeleri_getir():
            # Kritik kontrolünü Malzeme sınıfının kendi metodu yapıyor
            malzeme = Malzeme(atolye_id, ad, int(stok), birim, int(kritik), id_)
            if malzeme.kritik_mi():
                etiket = ("kritik",)
                durum = "KRİTİK"
            else:
                etiket = ()
                durum = "Yeterli"
            self.malzeme_tablo.insert("", "end", tags=etiket, values=(
                id_, self.atolye_adlari.get(atolye_id, "?"), ad, malzeme.stok, birim, malzeme.kritik_seviye, durum))
            self.malzeme_satir_atolye[id_] = atolye_id


# Bu dosya tek başına çalıştırılırsa ekranı deneme amaçlı açar.
if __name__ == "__main__":
    from veritabani import VeriTabani

    ctk.set_appearance_mode("light")
    pencere = ctk.CTk()
    pencere.title("Hobi Takip — Malzeme")
    pencere.geometry("1100x700")
    pencere.configure(fg_color=ARKA)
    MalzemeEkrani(pencere, VeriTabani()).pack(fill="both", expand=True)
    pencere.mainloop()
