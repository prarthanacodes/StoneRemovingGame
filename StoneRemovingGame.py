# The objective of this game is to make your opponent remove the last stone in the game to win.
import random
# Starts with 30 stones
stones = 30
error_message = "ERROR\nExiting program"
losing_message = "Sorry, the computer won this time."
winning_message = "Congrats! You won!"
computer_choice_list = [1, 2, 3]
# The logic of the turn variable is that if it isn't the user's turn, it's the computer's turn.
user_turn = False


# You can take away one two or three stones.
try:
    while stones >= 0:
        if stones == 4 and user_turn == False:
            print("There are 4 stones left.")
            print("The computer chose 2.")
            stones -= 3
            user_turn = True
            user_stones = int(
                input("How many stones do you want to remove? (1,2 or 3) "))
            if user_stones != 1:
                print("Sorry, but you only have 1 as a valid choice.")
                print(losing_message)
        elif stones == 3 and user_turn == False:
            print("There are 3 stones left.")
            print("The computer chose 2.")
            stones -= 2
            user_turn = True
            user_stones = int(
                input("How many stones do you want to remove? (1,2 or 3) "))
            if user_stones != 1:
                print("Sorry, but you only have 1 as a valid choice.")
                print(losing_message)
        elif stones == 2 and user_turn == False:
            print("There are 2 stones left.")
            print("The computer chose 1.")
            stones -= 1
            print(losing_message)
        elif stones == 1 and user_turn == False:
            print("There is 1 stone left.")
            print("The computer chose 1")
            stones -= 1
            print("There are 0 stones left.")
            print(winning_message)
        user_stones = int(
            input("How many stones do you want to remove? (1, 2 or 3) "))
        if user_stones != 1 and user_stones != 2 and user_stones != 3:
            print(error_message)
            break
        stones -= user_stones
        print(f"There are {stones} left.")
        user_turn = False
        computer_stones = computer_choice_list[random.randint(0, 2)]
        print(f"The computer chose {computer_stones}.")
        stones -= computer_stones
        print(f"There are {stones} left.")
        user_turn = True


except TypeError and ValueError:
    print(error_message)
