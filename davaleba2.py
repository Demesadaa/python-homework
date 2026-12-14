import math


def positive_int(prompt):
    while True:
        text = input(prompt).strip()
        if text.isdigit() and int(text) > 0:
            return int(text)
        print("შეიყვანეთ მთელი დადებითი რიცხვი.")


print("1. მართკუთხა სამკუთხედი")
a = positive_int("პირველი კათეტის სიგრძე: ")
b = positive_int("მეორე კათეტის სიგრძე: ")
hypotenuse = math.sqrt(a * a + b * b)
area = a * b / 2
print("ჰიპოთენუზა:", hypotenuse)
print("ფართობი:", area)

print()
print("2. წამების გადაყვანა")
total = positive_int("წამების რაოდენობა: ")
hours = total // 3600
minutes = (total % 3600) // 60
seconds = total % 60
print(f"{total} წამი არის {hours} საათი, {minutes} წუთი, {seconds} წამი")
