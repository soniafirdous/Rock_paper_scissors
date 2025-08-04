name=input("Enter your name:")
print(f"Hello {name}")

choice=input("Do you want to play Rock Paper Scissors? (yes/no): ").lower()
if choice == "yes":
    print("Let's play Rock Paper Scissors!")

    import random
    emojis_map={"rock":"🗻","paper":"📄","scissors":"✂"}
    while True:
        computer_choice=random.choice(["rock", "paper", "scissors"])
        user_choice = input("Enter a choice (rock/paper/scissors): ").lower()
       
        if user_choice not in ["rock", "paper", "scissors"]:
            print("invalid choice")
        else:
            print(f"you chose {emojis_map[user_choice]}, computer chose {emojis_map[computer_choice]}")
            if user_choice!=computer_choice:
                if user_choice=="rock"and computer_choice=="scissors":
                    print("rock smashes scissors, you win!")
                elif user_choice=="paper" and computer_choice=="rock":
                    print("paper covers rock, you win!")
                elif user_choice=="scissors" and computer_choice=="paper":
                    print("scissors cuts paper, you win!")
                elif user_choice=="rock" and computer_choice=="paper":
                    print("paper covers rock, you lose!")
                elif user_choice=="scissors"and computer_choice=="rock":
                    print("rock smashes scissors, you lose!")
                elif user_choice=="paper" and computer_choice=="scissors":
                    print("scissors cuts paper, you lose!")
            else:
                print("it's a tie!")
        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("Bye,thanks for playing")
            break
else:
    print("Bye")
            