class Persoon:
    def __init__(self, naam, leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd
persoon = Persoon("Justin", 16)
print(persoon.naam)
print(persoon.leeftijd)