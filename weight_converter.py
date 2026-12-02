weight = int(input("Please enter your weight: "))
unit = input("(L)bs or (Kgs)?: ")


if unit.upper == "L":
    converted_weight = weight * 0.454
    print(f"You are {converted_weight} kgs.")

else:
    converted_weight = weight // 0.454
    print(f"You are {converted_weight} lbs.")