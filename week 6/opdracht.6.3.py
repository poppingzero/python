class Persoon:
    def __init__(self, naam, leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd

    def begroet(self):
        print(f"ik heet {self.naam} en ik ben {self.leeftijd} jaar oud")
persoon = Persoon("Justin", 16)
persoon.begroet()