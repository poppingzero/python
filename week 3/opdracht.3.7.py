leeftijd = input("wat is je leeftijd?")
id = input("heb je een geldig id?(laat leeg voor nee)")
leeftijd = int(leeftijd)
id = bool(id)
if (leeftijd >= 18 and id == True):
    print("je mag een leeftijdsgebonden product kopen")
else: print("je mag geen leeftijdgebonden product kopen")