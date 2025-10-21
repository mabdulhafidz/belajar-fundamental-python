weight = int(input("Weight: "))
unit = input("(KG) or (L)bs: ")
if unit.upper() == "KG":
    converted = weight / 0.45
    print("Weight in Lbs: " + str(converted))
else: 
    converted = weight * 0.45
    print("Weight in Kgs: " + str(converted))
