# Task 1
while True:
    try:
        weight_kg = float(input('Insert mass in kgs: '))
        break
    except ValueError:
        print('Please insert a valid number')

is_height_valid = False

while not is_height_valid:
    try:
        height_m = float(input('Insert height in meters: '))
        bmi_result = weight_kg / height_m**2
        is_height_valid = True
    except ValueError:
        print('Please insert a valid number')
    except ZeroDivisionError:
        print('Cannot divide by zero!')

if bmi_result < 18.5:
    print('You are underweight')
elif 18.5 <= bmi_result < 25:
    print('You are in normal weight')
else:
    print('You are overweight')


# Task 2
while True:
    while True:
        try:
            left_number = float(input("insert first number: "))
            break
        except ValueError:
            print(" not a valid number.")

    while True:
        try:
            right_number = float(input("Insert second number: "))
            break
        except ValueError:
            print("please insert a valid number.")

    while True:
        try:
            chosen_operator = input("Choose x, :, +, or -: ").strip()

            if chosen_operator not in ["x", ":", "+", "-"]:
                raise ValueError("invalid operator.")
            else:
                break
        except ValueError as operator_error:
            print(operator_error)

    if chosen_operator == "x":
        print(left_number * right_number)
        break
    elif chosen_operator == "-":
        print(left_number - right_number)
        break
    elif chosen_operator == ":":
        try:
            print(left_number / right_number)
            break
        except ZeroDivisionError:
            print("Cannot divide by zero!")
    elif chosen_operator == "+":
        print(left_number + right_number)
        break


# Task 3
class DuplicateNumberError(Exception):
    pass


while True:
    while True:
        try:
            first_number = int(input("num1: "))
            break
        except ValueError:
            print("Insert an integer!")

    while True:
        try:
            second_number = int(input("num2: "))
            break
        except ValueError:
            print("Insert an integer!")

    while True:
        try:
            third_number = int(input("num3: "))
            break
        except ValueError:
            print("Insert an integer!")

    try:
        if (
            first_number == second_number
            or second_number == third_number
            or third_number == first_number
        ):
            raise DuplicateNumberError("The three numbers must be different.")

        largest_number = first_number

        if second_number > largest_number:
            largest_number = second_number

        if third_number > largest_number:
            largest_number = third_number

        print(f"Largest number: {largest_number}")
        break

    except DuplicateNumberError as duplicate_error:
        print(duplicate_error)