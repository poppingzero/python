eerste = input("voer de eerste nummer in")
tweede = input("voer de tweede nummer in")
eerste = float(eerste)
tweede = float(tweede)
som = eerste+tweede
verschil = eerste-tweede
product = eerste*tweede
print(som)
print(verschil)
print(product)
if tweede != 0:
    print(eerste/tweede)
else:
    print("delen is niet mogelijk")

