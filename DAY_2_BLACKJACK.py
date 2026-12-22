import random

CARDS = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

def deal_card():
    card = random.choice(CARDS)
    return card

def calculate_score(cards):
    total = sum(cards)
    if total == 21 and len(cards) == 2:
        return 0
    elif 11 in cards and total > 21:
        cards.remove(11)
        cards.append(1)
        return total
    else:
        return total

def compare(user_score, computer_score):
    outcome = ""
    if user_score == computer_score:
        outcome = "Draw"
    elif computer_score == 0:
        outcome = "Lose"
    elif user_score == 0:
        outcome = "Win"
    elif user_score > 21:
        outcome = "Lose"
    elif computer_score > 21:
        outcome = "Win"
    elif computer_score > user_score:
        outcome = "Lose"
    else:
        outcome = "Win"
    return outcome

def play_game():
    user_cards = []
    computer_cards = []
    is_game_over = False
    for i in range(0, 2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())


    while not is_game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"Your cards: {user_cards}")
        print(f"Your total: {user_score}")
        print(f"Dealer's First Card: {computer_cards[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            user_input = input("Type 'yes' to get another card or 'no' to pass: ").lower()
            if user_input == "yes":
                user_cards.append(deal_card())
                print(f"Your cards: {user_cards}")

            else:
                is_game_over = True


    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)



    print(f"Your Final Deck: {user_cards}")
    print(f"Dealer's Final Deck: {computer_cards}")
    print(f"Your Final Total: {user_score}")
    print(f"Dealer's Final Total: {computer_score}")
    print(f"You {compare(user_score, computer_score)}")

while input("Type 'yes' to play: ").lower() == "yes":
    play_game()









