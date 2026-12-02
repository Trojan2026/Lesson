price = 1000000

has_good_credit = False


if has_good_credit:
    down_payment = int(price) * 0.1
    print(f"Congratulations, you qualify for a loan. Please put down ${down_payment}.")

else:
    deposit = int(price) * 0.2
    print(f"Congarulations, you qualify for a loan. Please put down ${deposit}")

print("Thank you for banking with us.")