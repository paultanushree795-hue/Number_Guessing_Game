from random import randint

random_number = randint(1, 100)
a = 0
guess = 0

register_name = input("For playing the game at first register your name:")

print(f"Welcome {register_name} to our number guessing game!")

while a != random_number:
    try:
        a = int(input("Guess the number: "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    if a > random_number:
        print("Enter a lower number please")
    elif a < random_number:
        print("Enter a higher number please")

    guess += 1

print(f"Congrats! {register_name} You guessed the number {random_number} in {guess} attempts")
print("You Win!")