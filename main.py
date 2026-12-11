import matplotlib.pyplot as plt
from datetime import date, timedelta
import json
from pathlib import Path

def initialize():

    global corrina, stephen

    json_file = Path("corrina.json")

    try:

        with json_file.open("r") as file:

            stephen = json.load(file)

    except FileNotFoundError:

        with json_file.open("w") as file:

            json.dump(stephen, file, indent=4)

    json_file = Path("corrina.json")

    try:

        with json_file.open("r") as file:

            corrina = json.load(file)

    except FileNotFoundError:

        with json_file.open("w") as file:

            json.dump(corrina, file, indent=4)

    return

def fetch_and_validate_weight(name: str):

    class InvalidWeightError(Exception):

        pass

    is_valid = False

    weight_in_pounds = None

    weight_str = input(f"Please enter {name}'s weight in pounds: ")

    # Check that the weight input is a float
    try:

        weight_in_pounds = float(weight_str)

        if weight_in_pounds <= 0.0:

            raise InvalidWeightError

    except ValueError:

        print("Error: You have not entered a valid weight.")
        print("Try again.")

    except InvalidWeightError:

        print("Error: You have entered a weight less than or equal to zero.")
        print("Try again.")

    else:

        is_valid = True

    return is_valid, weight_in_pounds

def convert(weight_in_pounds: float| None):

    stones = None

    pounds = None

    if weight_in_pounds is not None:

        POUNDS_PER_STONE = 14.0

        stones = int(weight_in_pounds / POUNDS_PER_STONE)

        remainder_pounds = round(weight_in_pounds % POUNDS_PER_STONE)

        pounds = round(remainder_pounds, 1)

    else:

        pass

    return stones, pounds

def update_user_weight(user_name: str):
    """
    This function updates the weight record of a given user.

    It prompts for a weight in pounds and checks that it is a valid float greater than zero.

    If it is valid, it then verifies that the correct weight has been entered, giving the user
    the opportunity to enter a new weight in pounds again.

    :param user_name:
    :return:
    """

    POUNDS_PER_KG = 2.2

    METERS_PER_INCH = 0.0254

    INCHES_PER_FOOT = 12

    HEIGHT_STEPHEN = (5 * INCHES_PER_FOOT + 7) * METERS_PER_INCH

    HEIGHT_CORRINA = (5 * INCHES_PER_FOOT + 3) * METERS_PER_INCH

    todays_date = date.today().strftime("%d-%m-%Y")

    todays_date = (date.today() + timedelta(days=1)).strftime("%d-%m-%Y")

    weight_is_valid, weight_in_pounds = fetch_and_validate_weight(user_name)

    weight_is_not_valid = not weight_is_valid

    user_weight_not_verified = True

    while weight_is_not_valid or user_weight_not_verified:

        if weight_is_not_valid:

            weight_is_valid, weight_in_pounds = fetch_and_validate_weight(user_name)

            weight_is_not_valid = not weight_is_valid

        else:

            weight_is_verified = verify_weight(weight_in_pounds)

            if weight_is_verified == "Y" or weight_is_verified == "y":

                user_weight_not_verified = False

            else:

                weight_is_not_valid = True

                print("Try again...")
                print()

    if weight_in_pounds is not None:

        stones, pounds = convert(weight_in_pounds)

        if user_name == "Corrina":

            if todays_date not in corrina:

                corrina[todays_date] = {}

            else:

                pass

            bmi_corrina = round( weight_in_pounds / ( POUNDS_PER_KG * HEIGHT_CORRINA ** 2) )

            if stones is not None and pounds is not None:

                corrina[todays_date]["stones"] = stones
                corrina[todays_date]["pounds"] = pounds
                corrina[todays_date]["BMI"] = bmi_corrina

                with open("corrina.json", "w") as file:
                    json.dump(corrina, file, indent=4)

            else:

                pass

        elif user_name == "Stephen":

            if todays_date not in stephen:

                stephen[todays_date] = {}

            else:

                pass

            bmi_stephen = round( weight_in_pounds / ( POUNDS_PER_KG * HEIGHT_STEPHEN ** 2) )

            if stones is not None and pounds is not None:

                corrina[todays_date]["stones"] = stones
                corrina[todays_date]["pounds"] = pounds
                corrina[todays_date]["BMI"] = bmi_corrina

                with open("corrina.json", "w") as file:
                    json.dump(corrina, file, indent=4)

            else:

                pass

            stephen[todays_date]["stones"] = stones
            stephen[todays_date]["pounds"] = pounds

            with open("../Weight Recorder/stephen.json", "w") as file:
                json.dump(stephen, file, indent=4)


    else:

        pass


    else:

        pass

def verify_weight(weight):

    stones, pounds = convert(weight)

    print(f"A valid weight of {stones}st {pounds}lbs has been entered.")

    weight_is_verified = False

    verify_answer = input(f"Is this weight correctly entered (Y/N): ")

    return verify_answer

    # return

# corrina = { "10-12-2026" : convert(263.4) }
# stephen = { "10-12-2026" : convert(224.8) }

print("####################################################")
print("#                                                  #")
print("#         Weight Loss Record Program               #")
print("#                                                  #")
print("####################################################")
print()

corrina: dict[str, dict[str, int | float]] = {}
stephen: dict[str, dict[str, int | float]] = {}

initialize()

update_user_weight("Corrina")

update_user_weight("Stephen")





