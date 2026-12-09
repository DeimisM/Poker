
import random

spades_symbol = "♠"
hearts_symbol = "♥"
clubs_symbol = "♣"
diamonds_symbol = "♦"

spades = []
hearts = []
clubs = []
diamonds = []

deck = []

used_cards = []
community_cards = []

# players 0, 1, 2 and etc.
playerNames = ["You", "Mark", "John", "Mary", "Jamal", "Joe", "Donald", "Max"]
minPlayers:int = 2
maxPlayers:int = len(playerNames)
defaultPlayerCount:int = 6
playerInfo = {}

# cash vars
starting_money:int = 1000   # default value
#minStartingMoney:int = 500
#maxStartingMoney:int = 10000
small_blind_bet:int = 5
big_blind_bet:int = 2 * small_blind_bet
current_bet:int = big_blind_bet
#pot:int = 0

# turn vars stored as a number; default values
who_is_small_blind:int = 0
who_is_big_blind:int = 1
whose_turn_it_is:int = who_is_big_blind + 1

# for bot logic:
game_stage:int = 0      # 0 = preflop;   1 = flop;   2 = turn;   3 = river;   4 = showdown


def main():
    create_a_deck_of_cards()
    generate_community_cards()

    # Acquires the number of players
    playerCount = 0
    while playerCount == 0:
        a = input("How many players will be playing?\nMin: 2, Max: 8\n")
        if a == "":
            playerCount = defaultPlayerCount
            break
        else:
            try:
                a = int(a)
                if minPlayers <= a <= maxPlayers:
                    playerCount = a
                else:
                    print("Invalid input\n")
            except:
                print("Invalid input\n")

    create_players(playerCount)

    '''
    note to self:
    1. Implement losing for player and bots (when cash < 0)
    2. Implement bot logic for actions
    '''


    print(playerInfo[f"player{who_is_small_blind}"]["money"])
    print(playerInfo[f"player{who_is_big_blind}"]["money"])

    keep_playing = True
    while keep_playing == True:
        # the game starts (preflop)
        global pot
        pot = 0

        playerInfo[f"player{who_is_small_blind}"]["money"] -= small_blind_bet
        pot += small_blind_bet
        playerInfo[f"player{who_is_big_blind}"]["money"] -= big_blind_bet
        pot += big_blind_bet




        # flop
        break

    print(playerInfo[f"player{who_is_small_blind}"]["money"])
    print(playerInfo[f"player{who_is_big_blind}"]["money"])
    print(pot)




    deal_cards_to_players()
    #print(playerInfo)



def deal_cards_to_players():
    '''
    Deals cards to every player
    '''
    for i in playerInfo:
        playerInfo[i].update({"card1":random_card(), "card2":random_card()})
    return None

def create_players(number_of_players:int):
    '''
    Creates the amount of players specified and assigns them names, money
    '''
    for i in range(number_of_players):
        playerInfo[f"player{i}"] = {"name":playerNames[i], "money":starting_money}
    return None

def generate_community_cards():
    '''
    generate community cards (5)
    '''
    while True:
        if len(community_cards) == 5:
            break
        elif len(community_cards) < 5:
            community_cards.append(random_card())
    return None

def create_a_deck_of_cards():
    # Create card values
    for i in range(1, 14):
        if i == 1:
            spades.append("A")
            hearts.append("A")
            clubs.append("A")
            diamonds.append("A")
        elif i < 11:
            spades.append(str(i))
            hearts.append(str(i))
            clubs.append(str(i))
            diamonds.append(str(i))
        elif i == 11:
            spades.append("J")
            hearts.append("J")
            clubs.append("J")
            diamonds.append("J")
        elif i == 12:
            spades.append("Q")
            hearts.append("Q")
            clubs.append("Q")
            diamonds.append("Q")
        elif i == 13:
            spades.append("K")
            hearts.append("K")
            clubs.append("K")
            diamonds.append("K")

    # add suits to values
    for i in range(0, len(spades)):
        spades[i] += (spades_symbol)
        hearts[i] += (hearts_symbol)
        clubs[i] += (clubs_symbol)
        diamonds[i] += (diamonds_symbol)

    # put it all into a deck
    for i in range(len(spades)):
        deck.append(spades[i])
        deck.append(hearts[i])
        deck.append(clubs[i])
        deck.append(diamonds[i])
    return None

def random_card():
    '''
    Returns a random card from the deck
    '''
    while True:
        possible_card = random.choice(deck)
        if possible_card not in used_cards:
            used_cards.append(possible_card)
            return possible_card



main()

#deal_to_a_player(1)
