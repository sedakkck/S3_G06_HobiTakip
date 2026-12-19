import customtkinter as ctk

from veritabani import VeriTabani
from ana_pencere import AnaPencere

if __name__ == "__main__":
    ctk.set_appearance_mode("light")
    # Ekran ölçeklendirmesi yüksek (%125-%150) bilgisayarlarda her şey sığsın diye biraz küçültüyoruz
    ctk.set_widget_scaling(0.9)
    uygulama = AnaPencere(VeriTabani())
    uygulama.mainloop()
