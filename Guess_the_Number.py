import random
def welcome():
    print("Welcome to 'Guess Game'")
    print("Computer will guess a number between 1-100")
    print("you have to guess it ...")
    print("let's go ;) ")
    print()

def finish(number, count):
    print("Good game")
    print(f"my number was {number} and you found it in {count }")
    print()
    replay = input("Do you want to play again? (Y/N) ")
    if replay.strip().upper() in ('Y', 'YES'):
        return True
    else:
        return False
def win(computer_number, guess):
    return computer_number == guess
        
def answer(computer, user):
    if computer > user:
        return "My number is larger"
    if computer < user:
        return "My number is smaller"
            
    return "Wow! You won ;)"

def get_a_guess():
    ans = input("What's your guess? ")
    return int(ans)

welcome()
continue_playing = True
while(continue_playing):
    computer_number = random.randint(1, 100)
    
    guess = 0
    count = 0
    while(not win(computer_number, guess)):
        guess = get_a_guess()
        count += 1
        print(answer(computer_number, guess))
    continue_playing = finish(computer_number, count)
#Sina-Afshar
#Github --> @Sina7586
