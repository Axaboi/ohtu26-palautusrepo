class Komentotehdas:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._komennot = {
            "Summa": Summa(sovelluslogiikka, lue_syote),
            "Erotus": Erotus(sovelluslogiikka, lue_syote),
            "Nollaus": Nollaus(sovelluslogiikka),
        }

    def hae(self, komento):
        return self._komennot[komento]

class PeruutettavaKomento:
    def __init__(self, sovelluslogiikka):
        self._sovelluslogiikka = sovelluslogiikka
        self._edellinen_arvo = None
        self._suoritettu = False

    def _tallenna_arvo(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()
        self._suoritettu = True

    def kumoa(self):
        if self._suoritettu:
            self._sovelluslogiikka.aseta_arvo(self._edellinen_arvo)
            self._suoritettu = False


class Laskutoimitus(PeruutettavaKomento):
    def __init__(self, sovelluslogiikka, lue_syote):
        super().__init__(sovelluslogiikka)
        self._lue_syote = lue_syote

    def _operandi(self):
        try:
            return int(self._lue_syote())
        except ValueError:
            return 0


class Summa(Laskutoimitus):
    def suorita(self):
        self._tallenna_arvo()
        self._sovelluslogiikka.plus(self._operandi())


class Erotus(Laskutoimitus):
    def suorita(self):
        self._tallenna_arvo()
        self._sovelluslogiikka.miinus(self._operandi())


class Nollaus(PeruutettavaKomento):
    def suorita(self):
        self._tallenna_arvo()
        self._sovelluslogiikka.nollaa()