
import random
def roll_dice(num_of_dice):
    result = []
    for _ in range(num_of_dice):
        result.append(random.randint(1, 6))
    return result
        
 


while True:
    prompt = input("Roll the dice? (y/n): ").lower() #initiate a prompt
    if prompt == "y":
        num = int(input("How many die do you want to roll? "))
        roll = roll_dice(num)
        print(f"You rolled:  {roll} ")
    elif prompt == "n": #terminate when we type n
        break
    else:
        print("invalid choice!!")
print("Thanks for playing")   