class klant:
    def __init__(self, klant_id, naam, telefoonnummer):
        self.klant_id = klant_id
        self.naam = naam
        self.telefoonnummer = telefoonnummer

    def __str__(self):
        return f"{self.klant_id} {self.naam} {self.telefoonnummer}"

def klantenlijst():
    klanten = [
        klant(1, "justin", "06132126"),
        klant(2, "jayden", "06134987"),
        klant(3, "jan", "06123798"),
        klant(4, "bob", "06239232"),
        klant(5, "piet", "06187893"),
    ]
    return klanten

lijst = klantenlijst()
for k in lijst:
    print(k)