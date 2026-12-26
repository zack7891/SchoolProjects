"""Fuel efficiency of a multi-leg trip.

For each leg, enter the odometer reading at the end of the leg and the gallons
of gas used on that leg. The program prints the MPG for each leg and for the
whole trip.

File mode: the first line holds the starting odometer reading, and each later
line holds "odometer gallons" for one leg, separated by a space.
"""


def leg_mpg(start, end, gallons):
    return (end - start) / gallons


def report(start, legs):
    previous = start
    total_gallons = 0.0
    for number, (odometer, gallons) in enumerate(legs, start=1):
        print("Leg", number, "MPG:", round(leg_mpg(previous, odometer, gallons), 1))
        previous = odometer
        total_gallons += gallons
    if total_gallons > 0:
        print("\nThe total MPG for this trip is", round(leg_mpg(start, previous, total_gallons), 1), "MPG")


def from_file(file_name):
    with open(file_name, "r") as infile:
        lines = [line.split() for line in infile if line.strip()]
    start = float(lines[0][0])
    legs = [(float(odometer), float(gallons)) for odometer, gallons in lines[1:]]
    report(start, legs)


def from_keyboard():
    start = float(input("What is the starting odometer reading? "))
    legs = []
    more = "yes"
    while more[:1].lower() == "y":
        odometer = float(input("What is the odometer reading at the end of this leg? "))
        gallons = float(input("How many gallons of gas did you use on this leg? "))
        legs.append((odometer, gallons))
        more = input("Do you have more information to enter (yes or no)? ")
    report(start, legs)


def start_program():
    answer = input("Do you have a file to upload? (Yes or No) ")
    if answer.strip().lower() == "yes":
        from_file(input("What file are the numbers in? "))
    else:
        from_keyboard()


if __name__ == "__main__":
    start_program()
