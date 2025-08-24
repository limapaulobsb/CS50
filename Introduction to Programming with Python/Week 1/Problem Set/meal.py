# def main():
#     time = input("Enter a time: ")
#     hours = convert(time)
#     if 7 <= hours <= 8:
#         print("breakfast time")
#     elif 12 <= hours <= 13:
#         print("lunch time")
#     elif 18 <= hours <= 19:
#         print("dinner time")


# def convert(time):
#     if time.endswith("a.m.") or time.endswith("p.m."):
#         modified_time = time[:-5]
#     else:
#         modified_time = time
#     hours, minutes = modified_time.split(":")
#     if time.endswith("p.m."):
#         hours = int(hours) + 12
#     return int(hours) + int(minutes) / 60


# if __name__ == "__main__":
#     main()

def main():
    time = input("Enter a time (e.g., '7:30 a.m.'): ")
    try:
        hours = convert(time)
        meal = get_meal_time(hours)
        if meal:
            print(meal)
        else:
            print("Not meal time")
    except ValueError as e:
        print(f"Invalid time format: {e}")


def convert(time):
    """
    Convert time string to hours as a float.

    Args:
        time (str): Time string in 'H:MM a.m./p.m.' or 'H:MM' format.

    Returns:
        float: Time in hours.
    """
    if time.endswith("a.m.") or time.endswith("p.m."):
        modified_time = time[:-5]
    else:
        modified_time = time
    hours, minutes = modified_time.split(":")
    hours = int(hours)
    minutes = int(minutes)
    if time.endswith("p.m.") and hours != 12:
        hours += 12
    elif time.endswith("a.m.") and hours == 12:
        hours = 0
    return hours + minutes / 60


def get_meal_time(hours):
    """
    Determine the meal time based on the given hours.

    Args:
        hours (float): Time in hours.

    Returns:
        str: Meal time or None if not a meal time.
    """
    if 7 <= hours < 9:
        return "breakfast time"
    elif 12 <= hours < 14:
        return "lunch time"
    elif 18 <= hours < 20:
        return "dinner time"
    return None


if __name__ == "__main__":
    main()
