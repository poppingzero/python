class Persoon:
    def __init__(self, naam, leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd

    def begroet(self):
        print(f"ik heet {self.naam} en ik ben {self.leeftijd} jaar oud")
persoon = Persoon("Justin", 16)
persoon.begroet()
persoon1 = Persoon("bob", 31)
persoon2 = Persoon("Jan", 82)
persoon3 = Persoon("tuur", 22)
persoon1.begroet()
persoon2.begroet()
persoon3.begroet()