import random
MIN_NUMBER = 1
MAX_NUMBER = 10
MAGIC_NUMBER = random.randint(MIN_NUMBER, MAX_NUMBER)
NB_LIVES = 4

def ask_number(nb_min, nb_max):
    number_int = 0
    while number_int == 0:
        number_str = input("What is the magic number (between " + str(nb_min) + " and " + str(nb_max) + ") ? ")
        try:
            number_int = int(number_str)
        except:
            print("ERROR: You must enter a number! Please retry. ")
        else:
            if number_int < nb_min or number_int > nb_max:
                print(f"You can enter a number between {nb_min} and {nb_max}")
                number_int = 0
    return number_int

"""
number = 0
lives = NB_LIVES
while number != MAGIC_NUMBER and lives > 0:
    print(f"You have {lives} lives.")
    number = ask_number(1, 10)
    if number > MAGIC_NUMBER:
        print("The magic number is lower")
        lives -= 1
    elif number < MAGIC_NUMBER:
        print("The magic number is higher")
        lives -= 1
    else:
        print("You won!")

if lives == 0:
    print(f"You lost! Your magic number was: {MAGIC_NUMBER}")"""

win = False
for i in range(0, NB_LIVES):
    lives = NB_LIVES - i
    print(f"You have {lives} lives.")
    number = ask_number(1, 10)
    if number > MAGIC_NUMBER:
        print("The magic number is lower")
        lives -= 1
    elif number < MAGIC_NUMBER:
        print("The magic number is higher")
        lives -= 1
    else:
        print("You won!")
        win = True
        break

if not win:
    print(f"You lost! Your magic number was: {MAGIC_NUMBER}")