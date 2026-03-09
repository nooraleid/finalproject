def get_non_empty_text(prompt):
    """
    Ask the user for text until they enter something non-empty.

    :param prompt: text shown to the user
    :return: a non-empty string
    """
    while True:
        text = input(prompt).strip()
        if text != "":
            return text
        else:
            print("Please enter a value.")


def get_positive_int(prompt):
    """
    Ask the user for a positive integer.

    :param prompt: text shown to the user
    :return: a positive integer
    """
    while True:
        try:
            number = int(input(prompt))
            if number > 0:
                return number
            else:
                print("Please enter a positive number.")
        except:
            print("Invalid input. Please enter a whole number.")


def get_positive_float(prompt):
    """
    Ask the user for a positive float.

    :param prompt: text shown to the user
    :return: a positive float
    """
    while True:
        try:
            number = float(input(prompt))
            if number > 0:
                return number
            else:
                print("Please enter a positive number.")
        except:
            print("Invalid input. Please enter a number.")


def get_choice(prompt, options):
    """
    Ask the user to choose one option from a list.

    :param prompt: text shown to the user
    :param options: list of allowed options
    :return: the chosen option as a string
    """
    while True:
        answer = input(prompt).strip().lower()
        if answer in options:
            return answer
        else:
            print("Invalid choice. Options are:", options)


def get_yes_no(prompt):
    """
    Ask the user a yes/no question.

    :param prompt: text shown to the user
    :return: 'yes' or 'no'
    """
    return get_choice(prompt, ["yes", "no"])


def get_user_profile():
    """
    Collect user profile information.

    :return: dictionary with user profile data
    """
    print("=== USER PROFILE ===")
    user = {}

    user["name"] = get_non_empty_text("Enter your name: ")
    user["sex"] = get_choice("Enter your sex (male/female): ", ["male", "female"])
    user["age"] = get_positive_int("Enter your age: ")
    user["weight"] = get_positive_float("Enter your weight in kg: ")
    user["height"] = get_positive_float("Enter your height in cm: ")
    user["goal"] = get_choice(
        "Enter your goal (lose fat/maintain/gain muscle): ",
        ["lose fat", "maintain", "gain muscle"]
    )
    user["activity"] = get_choice(
        "Enter activity level (low/medium/high): ",
        ["low", "medium", "high"]
    )

    return user


def calculate_goals(user):
    """
    Calculate daily health goals based on the user profile.

    :param user: dictionary with user profile data
    :return: dictionary with protein, water, sleep, and steps goals
    """
    goals = {}

    # protein goal depends on fitness goal
    if user["goal"] == "gain muscle":
        goals["protein"] = user["weight"] * 1.8
    elif user["goal"] == "maintain":
        goals["protein"] = user["weight"] * 1.4
    else:
        goals["protein"] = user["weight"] * 1.2

    # water goal in liters
    goals["water"] = user["weight"] * 0.035

    # sleep target
    goals["sleep"] = 8

    # steps target depends on activity level
    if user["activity"] == "high":
        goals["steps"] = 10000
    elif user["activity"] == "medium":
        goals["steps"] = 8000
    else:
        goals["steps"] = 6000

    return goals


def get_daily_data():
    """
    Collect daily health data from the user.

    :return: dictionary with daily health data
    """
    print("\n=== DAILY CHECK-IN ===")
    day = {}

    day["sleep_hours"] = get_positive_float("How many hours did you sleep last night? ")
    day["protein"] = get_positive_float("How many grams of protein did you eat today? ")
    day["water"] = get_positive_float("How many liters of water did you drink today? ")
    day["steps"] = get_positive_int("How many steps did you walk today? ")
    day["exercise"] = get_yes_no("Did you exercise today? (yes/no): ")
    day["sugar"] = get_yes_no("Did you have sugary snacks or drinks today? (yes/no): ")
    day["junk_food"] = get_yes_no("Did you eat junk food / fast food today? (yes/no): ")
    day["fruits_vegetables"] = get_yes_no("Did you eat fruits or vegetables today? (yes/no): ")
    day["mood"] = get_positive_int("Rate your mood from 1 to 10: ")
    day["stress"] = get_positive_int("Rate your stress from 1 to 10: ")

    return day


def calculate_health_score(user, goals, day):
    """
    Calculate a health score and generate feedback.

    :param user: dictionary with user profile data
    :param goals: dictionary with calculated goals
    :param day: dictionary with daily health data
    :return: score and list of feedback messages
    """
    score = 50
    feedback = []

    # sleep
    if day["sleep_hours"] >= goals["sleep"]:
        score += 10
        feedback.append("Good sleep.")
    elif day["sleep_hours"] >= 6:
        score += 3
        feedback.append("Sleep was okay, but could be better.")
    else:
        score -= 10
        feedback.append("Too little sleep.")

    # protein
    if day["protein"] >= goals["protein"]:
        score += 10
        feedback.append("You reached your protein goal.")
    elif day["protein"] >= goals["protein"] * 0.8:
        score += 4
        feedback.append("You were close to your protein goal.")
    else:
        score -= 8
        feedback.append("Protein intake was too low.")

    # water
    if day["water"] >= goals["water"]:
        score += 8
        feedback.append("Good hydration.")
    elif day["water"] >= goals["water"] * 0.8:
        score += 3
        feedback.append("Hydration was decent.")
    else:
        score -= 6
        feedback.append("You should drink more water.")

    # steps
    if day["steps"] >= goals["steps"]:
        score += 8
        feedback.append("You reached your step goal.")
    elif day["steps"] >= goals["steps"] * 0.75:
        score += 3
        feedback.append("You were close to your step goal.")
    else:
        score -= 5
        feedback.append("Step count was too low.")

    # exercise
    if day["exercise"] == "yes":
        score += 10
        feedback.append("You exercised today.")
    else:
        score -= 5
        feedback.append("No exercise today.")

    # sugar
    if day["sugar"] == "yes":
        score -= 5
        feedback.append("Sugary food/drinks lowered your score.")
    else:
        score += 3
        feedback.append("Good job avoiding sugar.")

    # junk food
    if day["junk_food"] == "yes":
        score -= 8
        feedback.append("Junk food lowered your score.")
    else:
        score += 4
        feedback.append("Good food choices today.")

    # fruits and vegetables
    if day["fruits_vegetables"] == "yes":
        score += 5
        feedback.append("You ate fruits or vegetables.")
    else:
        score -= 3
        feedback.append("Try to add fruits or vegetables.")

    # mood
    if day["mood"] >= 8:
        score += 4
        feedback.append("Your mood was very good.")
    elif day["mood"] >= 5:
        score += 1
        feedback.append("Your mood was okay.")
    else:
        score -= 4
        feedback.append("Low mood affected your score.")

    # stress
    if day["stress"] >= 8:
        score -= 6
        feedback.append("High stress affected your score.")
    elif day["stress"] >= 5:
        score -= 2
        feedback.append("Stress was moderate.")
    else:
        score += 2
        feedback.append("Stress level was under control.")

    # keep score between 0 and 100
    if score < 0:
        score = 0
    if score > 100:
        score = 100

    return score, feedback


def classify_day(score):
    """
    Classify the day based on the final health score.

    :param score: final health score
    :return: classification string
    """
    if score >= 75:
        return "Healthy day"
    elif score >= 50:
        return "Average day"
    else:
        return "Unhealthy day"


def print_summary(user, goals, day, score, result, feedback):
    """
    Print a summary of the user's day.

    :param user: dictionary with user profile data
    :param goals: dictionary with calculated goals
    :param day: dictionary with daily health data
    :param score: final health score
    :param result: day classification
    :param feedback: list of feedback messages
    :return: None
    """
    print("\n=== DAILY HEALTH SUMMARY ===")
    print("Name:", user["name"])
    print("Goal:", user["goal"])
    print("Activity level:", user["activity"])

    print("\nRecommended goals:")
    print("Protein goal:", round(goals["protein"], 1), "g")
    print("Water goal:", round(goals["water"], 2), "L")
    print("Sleep goal:", goals["sleep"], "hours")
    print("Step goal:", goals["steps"])

    print("\nYour results today:")
    print("Sleep:", day["sleep_hours"], "hours")
    print("Protein:", day["protein"], "g")
    print("Water:", day["water"], "L")
    print("Steps:", day["steps"])
    print("Exercise:", day["exercise"])
    print("Sugar:", day["sugar"])
    print("Junk food:", day["junk_food"])
    print("Fruits/vegetables:", day["fruits_vegetables"])
    print("Mood:", day["mood"])
    print("Stress:", day["stress"])

    print("\nFinal score:", score, "/ 100")
    print("Result:", result)

    print("\nFeedback:")
    for item in feedback:
        print("-", item)


def main():
    """
    Run the Daily Health Score program.

    :return: None
    """
    print("WELCOME TO FITNESSBUD")
    user = get_user_profile()
    goals = calculate_goals(user)
    day = get_daily_data()
    score, feedback = calculate_health_score(user, goals, day)
    result = classify_day(score)
    print_summary(user, goals, day, score, result, feedback)


main()

