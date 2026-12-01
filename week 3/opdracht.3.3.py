eerste = input("voer de eerste nummer in")
tweede = input("voer de tweede nummer in")
eerste = float(eerste)
tweede = float(tweede)
if eerste > tweede:
    print(eerste)
elif eerste == tweede:
    print(eerste,tweede)
else:
    print(tweede)