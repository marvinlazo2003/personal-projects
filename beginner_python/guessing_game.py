def game():
    print("Welcome to marvin's simple game")
    correct_guess = 10
    attempt = 0
    tries = 0
    while attempt != correct_guess:
        attempt = int(input("Guess the lucky number: "))
        if attempt > correct_guess:
            print("greater than the correct guess")
        if attempt < correct_guess:
            print("less than the correct guess")
        tries = tries + 1

    print("Good Job! You got it correct in: ", tries, "tries!")
game();