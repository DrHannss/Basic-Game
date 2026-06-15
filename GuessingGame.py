import random

# Get user guess

def get_user_guess():
    guess = input("What's your guess? ")
    return int(guess)

# Check User Guess

def check_user_guess(guess, secret_number):
    if guess == secret_number:
        print("You are correct!")
        return True
    elif guess < secret_number:
        print("The number is higher!")
        return False
    else:
        print("The number is lower!")
        return False
    
def play_game():
    secret_number = random.randint(1, 50)
    attempts = 0

    while True:
        guess = get_user_guess()
        attempts +=1

        if check_user_guess(guess, secret_number):
            print(f"You got it in {attempts} attempts!")
            break

# Main Program

while True:
    play_game()
    again = input("Play again? (Y/N): ")
    if again.lower != "Y":
        print("Thanks for playing!")
        break
