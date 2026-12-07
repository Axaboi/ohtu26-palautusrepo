class Komentotehdas:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._komennot = {
            "Summa": Summa(sovelluslogiikka, lue_syote),
            "Erotus": Erotus(sovelluslogiikka, lue_syote),
            "Nollaus": Nollaus(sovelluslogiikka),
        }

    def hae(self, komento):
        return self._komennot[komento]


class Summa:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote

    def suorita(self):
        try:
            operandi = int(self._lue_syote())
        except ValueError:
            operandi = 0

        self._sovelluslogiikka.plus(operandi)


class Erotus(Summa):
    def suorita(self):
        try:
            operandi = int(self._lue_syote())
        except ValueError:
            operandi = 0

        self._sovelluslogiikka.miinus(operandi)


class Nollaus:
    def __init__(self, sovelluslogiikka):
        self._sovelluslogiikka = sovelluslogiikka

    def suorita(self):
        self._sovelluslogiikka.nollaa()