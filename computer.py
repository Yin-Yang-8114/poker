from cards import *
from utils import print_hand
from win_check import win_check,flash,split_hand
from player import replace_hand

def computer(cards):
    again =["Full House","Quartet"]
    hand = deel_card(cards,5)
    print_hand(hand)
    print(hand)
    have = win_check(hand)
    print(have)
    hand=replace_func(hand,have,cards)
    if have not in again:
        hand=replace_func(hand,have,cards)
        have = win_check(hand)
        print(hand)
        print(have)
    return hand,have



def check_index_to_replace(hand):
    replace = []
    values= [i[0] for i in hand]
    for index,num in enumerate(values):
        if values.count(num)==1:
            replace.append(index+1)
    return replace

def replace_func(hand,have,cards):
    while True:
        values,types = split_hand(hand)
        if flash(types):
            return hand
        if have == "Full House":
            return hand
        elif have == "Quartet":
            return hand
        elif have == "threesome":
            hand = replace_hand(hand,check_index_to_replace(hand),cards)
            return hand
        elif have == "Two pairs":
            hand = replace_hand(hand,check_index_to_replace(hand),cards)
            return hand
        elif have == "pair":
            hand = replace_hand(hand,check_index_to_replace(hand),cards)
            return hand
        else:
            hand=sorted(hand)
            print(hand)
            hand = replace_hand(hand,[3,4,5],cards)
            print(hand)
            return hand


computer(shuffle_cards(create_cards()))