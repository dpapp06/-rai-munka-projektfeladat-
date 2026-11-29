import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


def tisztit_szoveg_PD(szoveg):
    return " ".join(szoveg.split())


class Oldal_PD:
    def __init__(self, url):
        self.url = url
        self.leves = None

    def letolt(self):
        fejlec = {"User-Agent": "Mozilla/5.0"}
        valasz = requests.get(self.url, headers=fejlec, timeout=10)
        valasz.raise_for_status()
        self.leves = BeautifulSoup(valasz.text, "html.parser")

    def cim(self):
        elem = self.leves.find("title")
        if elem is None:
            return "Nincs cím"
        return tisztit_szoveg_XY(elem.get_text())

    def cimsorok(self):
        elemek = self.leves.find_all(["h1", "h2", "h3"])
        return [tisztit_szoveg_XY(elem.get_text()) for elem in elemek]

    def linkek(self):
        eredmeny = []
        for elem in self.leves.select("a[href]"):
            szoveg = tisztit_szoveg_XY(elem.get_text()) or "(nincs szöveg)"
            eredmeny.append((szoveg, urljoin(self.url, elem["href"])))
        return eredmeny

    def kepek(self):
        elemek = self.leves.find_all("img", src=True)
        return [urljoin(self.url, elem["src"]) for elem in elemek]