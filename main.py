import customtkinter as ctk

from veritabani import VeriTabani
from ana_pencere import AnaPencere

if __name__ == "__main__":
    ctk.set_appearance_mode("light")
    uygulama = AnaPencere(VeriTabani())
    uygulama.mainloop()
