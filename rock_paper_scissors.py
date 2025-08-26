import random

emojis = {
    "r": "🪨",
    "p": "📄",
    "s": "✂️"
}
choices = ('r', 'p', 's')
while True:
    player_choice = input("Rock , paper or scissors? (r/p/s): ").lower()
    if player_choice not in choices:
        print("Invalid choice")
        continue

    computer_choice = random.choice(choices)

    print(f'You chose {emojis[player_choice]}')
    print(f'Computer chose {emojis[computer_choice]}')

    if player_choice == computer_choice:
        print('Tie!')
    elif (
        (player_choice == 'r' and computer_choice == 's' ) or 
        (player_choice == 's' and computer_choice == 'p' ) or 
        (player_choice == 'p' and computer_choice == 'r' )):
        print('You win')
    else:
        print('you lose')
        
    should_continue = input('Another round? (y/n): ')
    if should_continue == 'n':
        break