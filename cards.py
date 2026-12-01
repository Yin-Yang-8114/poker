from random import shuffle

card_value ={1:"1",2:"2",3:"3",4:"4",5:"5",6:"6",7:"7",8:"8",9:"9",10:"10",11:"J",12:"Q",13:"K",14:"A"}
card_symbol={"H":"♥","S":"♠","D":"♦","C":"♣"}

def create_cards():
    cards = []
    for suit in ["H","S","D","C"]:
        for value in range(2, 15):
            cards.append((suit, value))
    return cards


def shuffle_cards(cards):
    shuffle(cards)
    return cards


def print_type(card,card_list):
    return(card_list[card])


def deel_card(cards, number_of_cards): 
    cards1 = []
    for i in range(number_of_cards):
        cards1.append(cards.pop())
    return cards1


