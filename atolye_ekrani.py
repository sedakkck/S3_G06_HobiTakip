"""Atölye ve Seans ekranı (GUI katmanı).

Bu dosyada SQL yoktur. Doğrulama kuralları model sınıflarında (Atolye, Seans),
kayıt işlemleri VeriTabani sınıfındadır. Bu ekran yalnızca:
  1. kutulardaki yazıları alır,
  2. model nesnesi oluşturur (hatalıysa ValueError'ı yakalayıp gösterir),
  3. VeriTabani metodunu çağırır,
  4. tabloyu yeniler.
"""
from datetime import datetime
from tkinter import ttk, messagebox

import customtkinter as ctk

from atolye import Atolye
from seans import Seans

# Renkler
VURGU = "#B5838D"
VURGU_KOYU = "#9D6B75"
SIL_RENK = "#E07A5F"
SIL_KOYU = "#C9654B"
GRI = "#B8B0AB"
GRI_KOYU = "#9E958F"
KART = "#FFFFFF"
ARKA = "#F7F1EE"
YAZI = "#4A3F45"

KATEGORILER = ["El Sanatları", "Resim", "Müzik", "Tekstil", "Mutfak", "Diğer"]


def tablo_stili_ayarla():
    stil = ttk.Style()
    stil.theme_use("clam")
    stil.configure("Treeview", background=KART, fieldbackground=KART,
                   foreground=YAZI, rowheight=28, font=("Segoe UI", 11), borderwidth=0)
    stil.configure("Treeview.Heading", background="#EADBD8", foreground=YAZI,
                   font=("Segoe UI", 11, "bold"), relief="flat")
    stil.map("Treeview", background=[("selected", VURGU)], foreground=[("selected", "white")])
    stil.map("Treeview.Heading", background=[("active", "#E0CBC7")])


class AtolyeEkrani(ctk.CTkFrame):
    def __init__(self, ana, vt):
        super().__init__(ana, fg_color=ARKA)
        self.vt = vt
        self.secili_atolye_id = None
        self.secili_seans_id = None

        tablo_stili_ayarla()
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.atolye_bolumu_olustur()
        self.seans_bolumu_olustur()

        self.atolyeleri_yenile()
        self.seanslari_yenile()

    # ------------------------------------------------------------ yardımcılar
    def kart_olustur(self, satir, baslik):
        kart = ctk.CTkFrame(self, fg_color=KART, corner_radius=16)
        kart.grid(row=satir, column=0, sticky="nsew", padx=16, pady=(16 if satir == 0 else 8, 8))
        kart.grid_columnconfigure(1, weight=1)
        kart.grid_rowconfigure(1, weight=1)
        ctk.CTkLabel(kart, text=baslik, font=("Segoe UI", 18, "bold"),
                     text_color=YAZI).grid(row=0, column=0, columnspan=2, sticky="w", padx=20, pady=(14, 6))
        return kart

    def etiketli_kutu(self, form, sira, etiket, ornek=""):
        ctk.CTkLabel(form, text=etiket, text_color=YAZI, anchor="w").grid(
            row=sira * 2, column=0, sticky="w", pady=(4, 0))
        kutu = ctk.CTkEntry(form, placeholder_text=ornek, width=230, corner_radius=10)
        kutu.grid(row=sira * 2 + 1, column=0, sticky="ew")
        return kutu

    def buton_satiri(self, form, sira, ekle, guncelle, sil, temizle):
        cerceve = ctk.CTkFrame(form, fg_color="transparent")
        cerceve.grid(row=sira, column=0, sticky="ew", pady=(14, 0))
        for i in range(2):
            cerceve.grid_columnconfigure(i, weight=1)
        ctk.CTkButton(cerceve, text="Ekle", command=ekle, fg_color=VURGU, hover_color=VURGU_KOYU,
                      corner_radius=10).grid(row=0, column=0, padx=(0, 4), pady=3, sticky="ew")
        ctk.CTkButton(cerceve, text="Güncelle", command=guncelle, fg_color=VURGU, hover_color=VURGU_KOYU,
                      corner_radius=10).grid(row=0, column=1, padx=(4, 0), pady=3, sticky="ew")
        ctk.CTkButton(cerceve, text="Sil", command=sil, fg_color=SIL_RENK, hover_color=SIL_KOYU,
                      corner_radius=10).grid(row=1, column=0, padx=(0, 4), pady=3, sticky="ew")
        ctk.CTkButton(cerceve, text="Temizle", command=temizle, fg_color=GRI, hover_color=GRI_KOYU,
                      corner_radius=10).grid(row=1, column=1, padx=(4, 0), pady=3, sticky="ew")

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

    def hata_goster(self, hata):
        if isinstance(hata, ValueError):
            messagebox.showwarning("Geçersiz giriş", str(hata))
        else:
            messagebox.showerror("İşlem yapılamadı", f"Beklenmeyen bir hata oluştu:\n{hata}")

    # ================================================================ ATÖLYE
    def atolye_bolumu_olustur(self):
        kart = self.kart_olustur(0, "🎨  Atölyeler")
        form = ctk.CTkFrame(kart, fg_color="transparent")
        form.grid(row=1, column=0, sticky="n", padx=(20, 10), pady=(0, 18))

        self.atolye_ad = self.etiketli_kutu(form, 0, "Atölye adı", "örn. Seramik Atölyesi")
        ctk.CTkLabel(form, text="Kategori", text_color=YAZI, anchor="w").grid(row=2, column=0, sticky="w", pady=(4, 0))
        self.atolye_kategori = ctk.CTkComboBox(form, values=KATEGORILER, width=230, corner_radius=10,
                                               button_color=VURGU, button_hover_color=VURGU_KOYU)
        self.atolye_kategori.set(KATEGORILER[0])
        self.atolye_kategori.grid(row=3, column=0, sticky="ew")
        self.atolye_aciklama = self.etiketli_kutu(form, 2, "Açıklama", "isteğe bağlı")
        self.buton_satiri(form, 6, self.atolye_ekle, self.atolye_guncelle,
                          self.atolye_sil, self.atolye_formu_temizle)

        self.atolye_tablo = self.tablo_olustur(kart, ("ID", "Ad", "Kategori", "Açıklama"),
                                               (50, 200, 130, 260))
        self.atolye_tablo.bind("<<TreeviewSelect>>", self.atolye_secildi)

    def atolye_formdan_oku(self):
        return Atolye(self.atolye_ad.get(), self.atolye_kategori.get().strip(),
                      self.atolye_aciklama.get().strip(), self.secili_atolye_id)

    def atolye_ekle(self):
        try:
            atolye = self.atolye_formdan_oku()
            atolye.id = None
            self.vt.atolye_ekle(atolye)
        except Exception as hata:
            self.hata_goster(hata)
            return
        self.atolye_formu_temizle()
        self.atolyeleri_yenile()

    def atolye_guncelle(self):
        if self.secili_atolye_id is None:
            messagebox.showinfo("Seçim yok", "Güncellemek için tablodan bir atölye seçin.")
            return
        try:
            self.vt.atolye_guncelle(self.atolye_formdan_oku())
        except Exception as hata:
            self.hata_goster(hata)
            return
        self.atolyeleri_yenile()
        self.seanslari_yenile()

    def atolye_sil(self):
        if self.secili_atolye_id is None:
            messagebox.showinfo("Seçim yok", "Silmek için tablodan bir atölye seçin.")
            return
        onay = messagebox.askyesno("Silme onayı", "Bu atölyeyi silmek istiyor musunuz?\n"
                                   "Atölyeye bağlı seanslar ve malzemeler de silinecek.")
        if not onay:
            return
        try:
            self.vt.atolye_sil(self.secili_atolye_id)
        except Exception as hata:
            self.hata_goster(hata)
            return
        self.atolye_formu_temizle()
        self.atolyeleri_yenile()
        self.seanslari_yenile()

    def atolye_secildi(self, _olay=None):
        secim = self.atolye_tablo.selection()
        if not secim:
            return
        id_, ad, kategori, aciklama = self.atolye_tablo.item(secim[0], "values")
        self.secili_atolye_id = int(id_)
        self.atolye_ad.delete(0, "end")
        self.atolye_ad.insert(0, ad)
        self.atolye_kategori.set(kategori)
        self.atolye_aciklama.delete(0, "end")
        self.atolye_aciklama.insert(0, aciklama)

    def atolye_formu_temizle(self):
        self.secili_atolye_id = None
        self.atolye_ad.delete(0, "end")
        self.atolye_kategori.set(KATEGORILER[0])
        self.atolye_aciklama.delete(0, "end")
        self.atolye_tablo.selection_remove(self.atolye_tablo.selection())
        self.focus()

    def atolyeleri_yenile(self):
        self.atolye_tablo.delete(*self.atolye_tablo.get_children())
        self.atolye_adlari = {}
        for id_, ad, kategori, aciklama in self.vt.atolyeleri_getir():
            self.atolye_tablo.insert("", "end", values=(id_, ad, kategori, aciklama or ""))
            self.atolye_adlari[id_] = ad
        # Seans formundaki atölye listesini de güncelle
        secenekler = [f"{id_} - {ad}" for id_, ad in self.atolye_adlari.items()]
        self.seans_atolye.configure(values=secenekler or ["Önce atölye ekleyin"])
        if self.seans_atolye.get() not in secenekler:
            self.seans_atolye.set(secenekler[0] if secenekler else "Önce atölye ekleyin")

    # ================================================================= SEANS
    def seans_bolumu_olustur(self):
        kart = self.kart_olustur(1, "📅  Seanslar")
        form = ctk.CTkFrame(kart, fg_color="transparent")
        form.grid(row=1, column=0, sticky="n", padx=(20, 10), pady=(0, 18))

        ctk.CTkLabel(form, text="Atölye", text_color=YAZI, anchor="w").grid(row=0, column=0, sticky="w", pady=(4, 0))
        self.seans_atolye = ctk.CTkComboBox(form, values=[], width=230, corner_radius=10, state="readonly",
                                            button_color=VURGU, button_hover_color=VURGU_KOYU)
        self.seans_atolye.grid(row=1, column=0, sticky="ew")

        tarih_saat = ctk.CTkFrame(form, fg_color="transparent")
        tarih_saat.grid(row=2, column=0, rowspan=2, sticky="ew")
        tarih_saat.grid_columnconfigure((0, 1), weight=1)
        ctk.CTkLabel(tarih_saat, text="Tarih", text_color=YAZI).grid(row=0, column=0, sticky="w", pady=(4, 0))
        ctk.CTkLabel(tarih_saat, text="Saat", text_color=YAZI).grid(row=0, column=1, sticky="w", padx=(8, 0), pady=(4, 0))
        self.seans_tarih = ctk.CTkEntry(tarih_saat, placeholder_text="2026-12-26", corner_radius=10, width=130)
        self.seans_tarih.grid(row=1, column=0, sticky="ew")
        self.seans_saat = ctk.CTkEntry(tarih_saat, placeholder_text="10:00", corner_radius=10, width=92)
        self.seans_saat.grid(row=1, column=1, sticky="ew", padx=(8, 0))

        kont_egit = ctk.CTkFrame(form, fg_color="transparent")
        kont_egit.grid(row=4, column=0, rowspan=2, sticky="ew")
        kont_egit.grid_columnconfigure(1, weight=1)
        ctk.CTkLabel(kont_egit, text="Kontenjan", text_color=YAZI).grid(row=0, column=0, sticky="w", pady=(4, 0))
        ctk.CTkLabel(kont_egit, text="Eğitmen", text_color=YAZI).grid(row=0, column=1, sticky="w", padx=(8, 0), pady=(4, 0))
        self.seans_kontenjan = ctk.CTkEntry(kont_egit, placeholder_text="8", corner_radius=10, width=80)
        self.seans_kontenjan.grid(row=1, column=0, sticky="ew")
        self.seans_egitmen = ctk.CTkEntry(kont_egit, placeholder_text="örn. Elif Kaya", corner_radius=10, width=142)
        self.seans_egitmen.grid(row=1, column=1, sticky="ew", padx=(8, 0))
        self.buton_satiri(form, 6, self.seans_ekle, self.seans_guncelle,
                          self.seans_sil, self.seans_formu_temizle)

        self.seans_tablo = self.tablo_olustur(
            kart, ("ID", "Atölye", "Tarih", "Saat", "Kontenjan", "Dolu", "Boş", "Eğitmen"),
            (50, 170, 100, 70, 95, 60, 60, 150))
        self.seans_tablo.tag_configure("dolu", foreground=SIL_RENK)
        self.seans_tablo.bind("<<TreeviewSelect>>", self.seans_secildi)

    def seans_formdan_oku(self):
        """Kutulardaki yazıları kontrol eder ve bir Seans nesnesi döndürür."""
        secim = self.seans_atolye.get()
        if " - " not in secim:
            raise ValueError("Lütfen bir atölye seçin.")
        atolye_id = int(secim.split(" - ")[0])

        tarih = self.seans_tarih.get().strip()
        saat = self.seans_saat.get().strip()
        egitmen = self.seans_egitmen.get().strip()
        try:
            datetime.strptime(tarih, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Tarih YYYY-AA-GG biçiminde olmalı (örn. 2026-12-26).")
        try:
            datetime.strptime(saat, "%H:%M")
        except ValueError:
            raise ValueError("Saat SS:DD biçiminde olmalı (örn. 10:00).")
        try:
            kontenjan = int(self.seans_kontenjan.get().strip())
        except ValueError:
            raise ValueError("Kontenjan tam sayı olmalı.")
        if egitmen == "":
            raise ValueError("Eğitmen adı boş olamaz.")

        # Güncellemede kayıtlı kişi sayısını da veriyoruz; kontenjan kuralını Seans sınıfı kontrol eder.
        dolu = self.vt.dolu_sayisi_getir(self.secili_seans_id) if self.secili_seans_id else 0
        return Seans(atolye_id, tarih, saat, kontenjan, egitmen, self.secili_seans_id, dolu)

    def seans_ekle(self):
        self.secili_seans_id = None
        try:
            self.vt.seans_ekle(self.seans_formdan_oku())
        except Exception as hata:
            self.hata_goster(hata)
            return
        self.seans_formu_temizle()
        self.seanslari_yenile()

    def seans_guncelle(self):
        if self.secili_seans_id is None:
            messagebox.showinfo("Seçim yok", "Güncellemek için tablodan bir seans seçin.")
            return
        try:
            self.vt.seans_guncelle(self.seans_formdan_oku())
        except Exception as hata:
            self.hata_goster(hata)
            return
        self.seanslari_yenile()

    def seans_sil(self):
        if self.secili_seans_id is None:
            messagebox.showinfo("Seçim yok", "Silmek için tablodan bir seans seçin.")
            return
        if not messagebox.askyesno("Silme onayı", "Bu seansı ve rezervasyonlarını silmek istiyor musunuz?"):
            return
        try:
            self.vt.seans_sil(self.secili_seans_id)
        except Exception as hata:
            self.hata_goster(hata)
            return
        self.seans_formu_temizle()
        self.seanslari_yenile()

    def seans_secildi(self, _olay=None):
        secim = self.seans_tablo.selection()
        if not secim:
            return
        id_, _atolye, tarih, saat, kontenjan, _dolu, _bos, egitmen = self.seans_tablo.item(secim[0], "values")
        self.secili_seans_id = int(id_)
        atolye_id = self.seans_satir_atolye[self.secili_seans_id]
        self.seans_atolye.set(f"{atolye_id} - {self.atolye_adlari.get(atolye_id, '')}")
        for kutu, deger in ((self.seans_tarih, tarih), (self.seans_saat, saat),
                            (self.seans_kontenjan, kontenjan), (self.seans_egitmen, egitmen)):
            kutu.delete(0, "end")
            kutu.insert(0, deger)

    def seans_formu_temizle(self):
        self.secili_seans_id = None
        for kutu in (self.seans_tarih, self.seans_saat, self.seans_kontenjan, self.seans_egitmen):
            kutu.delete(0, "end")
        self.seans_tablo.selection_remove(self.seans_tablo.selection())
        self.focus()

    def seanslari_yenile(self):
        self.seans_tablo.delete(*self.seans_tablo.get_children())
        self.seans_satir_atolye = {}
        for id_, atolye_id, tarih, saat, kontenjan, egitmen in self.vt.seanslari_getir():
            # Boş yer hesabını Seans sınıfının kendi metotları yapıyor
            seans = Seans(atolye_id, tarih, saat, kontenjan, egitmen, id_, self.vt.dolu_sayisi_getir(id_))
            etiket = ("dolu",) if seans.dolu_mu() else ()
            self.seans_tablo.insert("", "end", tags=etiket, values=(
                id_, self.atolye_adlari.get(atolye_id, "?"), tarih, saat,
                kontenjan, seans.dolu_sayisi, seans.bos_yer(), egitmen))
            self.seans_satir_atolye[id_] = atolye_id


# Bu dosya tek başına çalıştırılırsa ekranı deneme amaçlı açar.
if __name__ == "__main__":
    from veritabani import VeriTabani

    ctk.set_appearance_mode("light")
    pencere = ctk.CTk()
    pencere.title("Hobi Takip — Atölye ve Seans")
    pencere.geometry("1100x760")
    pencere.configure(fg_color=ARKA)
    vt = VeriTabani()
    AtolyeEkrani(pencere, vt).pack(fill="both", expand=True)
    pencere.mainloop()
    vt.kapat()