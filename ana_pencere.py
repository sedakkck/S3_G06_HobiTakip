"""Ana pencere: üç sekmeyi (Atölye/Seans, Katılımcı/Rezervasyon, Malzeme) bir araya getirir."""
import customtkinter as ctk

from atolye_ekrani import AtolyeEkrani, ARKA, YAZI, VURGU, VURGU_KOYU
from malzeme_ekrani import MalzemeEkrani
from rezervasyon_ekrani import RezervasyonEkrani


class AnaPencere(ctk.CTk):
    def __init__(self, vt):
        super().__init__()
        self.vt = vt
        self.title("Hobi Takip Sistemi")
        self.geometry("1150x800")
        self.minsize(1000, 700)
        # Pencere tam ekran açılsın (küçük ekranlarda butonlar taşmasın)
        self.after(0, lambda: self.state("zoomed"))
        self.configure(fg_color=ARKA)

        ctk.CTkLabel(self, text="Hobi Takip Sistemi", font=("Segoe UI", 24, "bold"),
                     text_color=YAZI).pack(anchor="w", padx=24, pady=(16, 0))

        self.sekmeler = ctk.CTkTabview(self, fg_color=ARKA, command=self.sekme_degisti,
                                       segmented_button_selected_color=VURGU,
                                       segmented_button_selected_hover_color=VURGU_KOYU)
        self.sekmeler.pack(fill="both", expand=True, padx=8, pady=(0, 8))

        self.ekranlar = {}
        sekme = self.sekmeler.add("Atölye / Seans")
        self.ekranlar["Atölye / Seans"] = AtolyeEkrani(sekme, vt)

        sekme = self.sekmeler.add("Katılımcı / Rezervasyon")
        self.ekranlar["Katılımcı / Rezervasyon"] = RezervasyonEkrani(sekme, vt)

        sekme = self.sekmeler.add("Malzeme")
        self.ekranlar["Malzeme"] = MalzemeEkrani(sekme, vt)

        for ekran in self.ekranlar.values():
            ekran.pack(fill="both", expand=True)

        self.protocol("WM_DELETE_WINDOW", self.kapat)

    def sekme_degisti(self):
        # Bir sekmede yapılan değişiklik (yeni atölye, seans, rezervasyon) diğerinde de görünsün
        secili = self.sekmeler.get()
        if secili == "Atölye / Seans":
            self.ekranlar["Atölye / Seans"].seanslari_yenile()
        elif secili == "Katılımcı / Rezervasyon":
            self.ekranlar["Katılımcı / Rezervasyon"].yenile()
        elif secili == "Malzeme":
            self.ekranlar["Malzeme"].malzemeleri_yenile()

    def kapat(self):
        self.vt.kapat()
        self.destroy()
