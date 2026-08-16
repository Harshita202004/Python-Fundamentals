import random

youstr = input("Enter your choice (s for snake, w for water, g for gun): ")
youdict = {"s": 1, "w": -1, "g": 0}
reversedict = {1: "snake", -1: "water", 0: "gun"}

# Convert your choice to number
you = youdict[youstr]

# Randomly choose for computer
computer = random.choice([1, -1, 0])

print(f"You chose {reversedict[you]}")
print(f"Computer chose {reversedict[computer]}")

if computer == you:
    print("It's a draw!")

elif (computer == -1 and you == 1) or \
     (computer == 1 and you == 0) or \
     (computer == 0 and you == -1):
    print("You win!")

else:
    print("You lose!")
