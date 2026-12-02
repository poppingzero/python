prijs = input("wat is de prijs van de product?")
lid = input("ben je lid? (laat leeg als je geen lid bent)")
prijs = float(prijs)
lid = bool(lid)
if (lid == True):
    print(prijs*0.90)
else:
    print(prijs)