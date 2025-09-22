from random import randint

print("Welcome to dice roller!")
print("Which die would you like to roll?")
print("Available dice, d4, d6, d8, d10, d12, d20")

die_sides = int(input("Which die would you like to roll? (enter 4, 6, 8, 10, 12, 20):"))

if die_sides == 4 or die_sides == 6 or die_sides == 8 or die_sides == 10 or die_sides == 12 or die_sides == 20:
    die_result = randint(1, die_sides)
    print(f"You rolled a d{die_sides}: {die_result}")
    print("All done!")
else:
    print("Sorry, you didn't enter a valid dice sides. Please run the program again.")

