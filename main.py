import tkinter as tk
from tkinter import ttk, messagebox
import webbrowser
import requests
from elemzo_PD import Oldal_PD


class Alkalmazas_PD:
    def __init__(self, ablak):
        self.ablak = ablak
        ablak.title("Weboldal-elemző")
        ablak.geometry("950x520")

        felso = ttk.Frame(ablak, padding=8)
        felso.pack(fill="x")

        self.url_mezo = ttk.Entry(felso)
        self.url_mezo.insert(0, "https://")
        self.url_mezo.pack(side="left", fill="x", expand=True)
        self.url_mezo.bind("<Return>", self.elemez)

        gomb = ttk.Button(felso, text="Elemzés", command=self.elemez)
        gomb.pack(side="left", padx=(8, 0))

        self.allapot = ttk.Label(ablak, text="Adj meg egy weboldal-címet!", padding=8)
        self.allapot.pack(fill="x")

        kozep = ttk.Frame(ablak, padding=(8, 0, 8, 8))
        kozep.pack(fill="both", expand=True)

        oszlopok = ("tipus", "tartalom", "hivatkozas")
        self.tabla = ttk.Treeview(kozep, columns=oszlopok, show="headings")
        self.tabla.heading("tipus", text="Típus")
        self.tabla.heading("tartalom", text="Tartalom")
        self.tabla.heading("hivatkozas", text="Hivatkozás")
        self.tabla.column("tipus", width=90, stretch=False)
        self.tabla.column("tartalom", width=380)
        self.tabla.column("hivatkozas", width=420)
        self.tabla.bind("<Double-1>", self.megnyit)

        gorgeto = ttk.Scrollbar(kozep, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=gorgeto.set)
        self.tabla.pack(side="left", fill="both", expand=True)
        gorgeto.pack(side="left", fill="y")

    def elemez(self, esemeny=None):
        url = self.url_mezo.get().strip()
        oldal = Oldal_PD(url)
        try:
            oldal.letolt()
        except (requests.RequestException, ValueError) as hiba:
            messagebox.showerror("Hiba", f"Nem sikerült letölteni az oldalt:\n{hiba}")
            return

        self.tabla.delete(*self.tabla.get_children())

        for cimsor in oldal.cimsorok():
            self.tabla.insert("", "end", values=("Címsor", cimsor, ""))
        for szoveg, hivatkozas in oldal.linkek():
            self.tabla.insert("", "end", values=("Link", szoveg, hivatkozas))
        for kep in oldal.kepek():
            self.tabla.insert("", "end", values=("Kép", "", kep))

        darab = len(self.tabla.get_children())
        self.allapot.config(text=f"{oldal.cim()} - {darab} elem található")

    def megnyit(self, esemeny):
        kijelolt = self.tabla.selection()
        if not kijelolt:
            return
        hivatkozas = self.tabla.item(kijelolt[0], "values")[2]
        if hivatkozas:
            webbrowser.open(hivatkozas)


root = tk.Tk()
app = Alkalmazas_PD(root)
root.mainloop()