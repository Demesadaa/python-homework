import random

secret = random.randint(1, 100)
lives = 5

print("ჩავიფიქრე რიცხვი 1-დან 100-მდე. გაქვთ 5 სიცოცხლე.")

while lives > 0:
    try:
        guess = int(input(f"\nსიცოცხლე: {lives}. შეიყვანეთ რიცხვი: "))
    except ValueError:
        print("გთხოვთ, შეიყვანოთ მთელი რიცხვი.")
        continue

    if guess < 1 or guess > 100:
        print("რიცხვი უნდა იყოს 1-დან 100-მდე.")
        continue

    if guess == secret:
        print("თქვენ მოიგეთ!")
        break

    lives -= 1

    if secret > guess:
        print(f"ჩაფიქრებული რიცხვი მეტია, ვიდრე {guess}.")
    else:
        print(f"ჩაფიქრებული რიცხვი ნაკლებია, ვიდრე {guess}.")
else:
    print(f"\nთქვენ წააგეთ. ჩაფიქრებული რიცხვი იყო {secret}.")
