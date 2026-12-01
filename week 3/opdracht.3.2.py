leeftijd = int(input("wat is je leeftijd?"))
if leeftijd < 13:
    print("je bent een kind")
elif leeftijd >= 13 and leeftijd <= 17:
    print("je bent een tiener")
else:
    print("je bent een volwassen")