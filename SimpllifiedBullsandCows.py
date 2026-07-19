import random

answer = str(random.randint(1000, 9999))
guess = int(input("Guess a number between 1000 and 9999: "))

while 1000 <= guess <= 9999:
    if guess == int(answer):
        print(f"Correct! The number is {answer}")
        break
    else:
        x = 0
        guess_str = str(guess)
        while x <= 3:
            if guess_str[x] == answer[x]:
              print(f"Correct! {guess_str[x]} is in position {x + 1}")
              x+= 1
            else:
                x+= 1
    guess = int(input("Guess a number between 1000 and 9999: "))


while guess < 1000 or guess > 9999:
    guess = int(input("Guess a number between 1000 and 9999: "))
