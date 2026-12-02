gewicht = float(input("wat is je gewicht in kg? "))
lengte = float(input("wat is je lengte in cm? ")) / 100
bmi = gewicht / lengte ** 2
if bmi < 18.5:
    print("je bent ondergewicht")
elif bmi < 25:
    print("je hebt een gezond gewicht")
else:
    print("je bent overgewicht")