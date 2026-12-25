# დავალება 1: ფაქტორიალი
text = input("შეიყვანეთ მთელი არაუარყოფითი რიცხვი: ").strip()

if text.isdecimal():
    number = int(text)
    factorial = 1

    for i in range(number, 1, -1):
        factorial *= i

    print(f"{number}-ის ფაქტორიალი არის {factorial}")
else:
    print("არასწორი მნიშვნელობა. შეიყვანეთ მთელი არაუარყოფითი რიცხვი.")


# დავალება 2: გამრავლების ტაბულა
for i in range(1, 10):
    for j in range(1, 10):
        print(f"{i} * {j} = {i * j}")


# დავალება 3: გადასახადის აპარატი
remaining = 50
print(f"გადასახდელი თანხაა {remaining} ლარი")

while remaining > 0:
    bill = input("მოათავსეთ კუპიურა (5, 10 ან 20): ").strip()

    if bill not in ("5", "10", "20"):
        print("გთხოვთ, შეიტანოთ ვალიდური კუპიურა")
        continue

    remaining -= int(bill)

    if remaining > 0:
        print(f"დარჩა გადასახდელი {remaining} ლარი")

print("გადასახადი გადახდილია")

if remaining < 0:
    print(f"გეკუთვნით {-remaining} ლარი ხურდა")
