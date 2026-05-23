import random

SUITS = ["♠", "♥", "♦", "♣"]
VALUES = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]

def fresh_deck():
    deck = [{"suit": s, "val": v} for s in SUITS for v in VALUES]
    random.shuffle(deck)
    return deck

def card_value(val):
    if val in ["J", "Q", "K"]:
        return 10
    if val == "A":
        return 11
    return int(val)

def hand_total(cards):
    total = sum(card_value(c["val"]) for c in cards)
    aces = sum(1 for c in cards if c["val"] == "A")
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
    return total

def is_bust(cards):
    return hand_total(cards) > 21

def is_blackjack(cards):
    return len(cards) == 2 and hand_total(cards) == 21

def basic_strategy_advice(player_cards, dealer_card):
    total = hand_total(player_cards)
    has_ace = any(c["val"] == "A" for c in player_cards)
    can_split = len(player_cards) == 2 and player_cards[0]["val"] == player_cards[1]["val"]
    dv = card_value(dealer_card["val"])

    if can_split:
        pv = player_cards[0]["val"]
        if pv == "A" or pv == "8":
            return {"action": "Dividi", "reason": "Assi e 8 si dividono sempre: due mani forti invece di una debole."}
        if pv in ["10", "J", "Q", "K"]:
            return {"action": "Stai", "reason": "20 è una mano fortissima, non dividere mai i 10."}
        if pv == "9" and dv in [2,3,4,5,6,8,9]:
            return {"action": "Dividi", "reason": "Due 9 contro banco debole: meglio due mani da 9 che una da 18."}
        if pv == "7" and dv <= 7:
            return {"action": "Dividi", "reason": "Banco debole, dividere i 7 aumenta le probabilità."}
        if pv == "6" and dv <= 6:
            return {"action": "Dividi", "reason": "Contro banco molto debole, dividere i 6 è ottimale."}
        if pv in ["2", "3"] and dv <= 7:
            return {"action": "Dividi", "reason": "Contro banco debole, due mani da 2/3 hanno più potenziale."}

    if has_ace and len(player_cards) == 2:
        other = next((c for c in player_cards if c["val"] != "A"), None)
        ov = card_value(other["val"]) if other else 0
        if ov >= 9:
            return {"action": "Stai", "reason": "Asso + carta alta = mano morbida forte, stai."}
        if ov == 8:
            return {"action": "Raddoppia" if dv == 6 else "Stai", "reason": "19 morbido: raddoppia solo contro il 6 del banco."}
        if ov == 7:
            if dv in [3,4,5,6]:
                return {"action": "Raddoppia", "reason": "18 morbido vs banco debole: raddoppia."}
            elif dv >= 7:
                return {"action": "Stai", "reason": "18 morbido vs banco forte: stai."}
            else:
                return {"action": "Pesca", "reason": "18 morbido vs banco 2: pesca."}
        if ov == 6:
            return {"action": "Raddoppia" if dv in [3,4,5,6] else "Pesca", "reason": "Asso+6: raddoppia contro banco debole, altrimenti pesca."}
        return {"action": "Raddoppia" if dv in [4,5,6] else "Pesca", "reason": "Mano morbida bassa: pesca o raddoppia contro banco debole."}

    if total >= 17:
        return {"action": "Stai", "reason": "Con 17+, stai sempre. Il rischio di sballare è troppo alto."}
    if total >= 13 and dv <= 6:
        return {"action": "Stai", "reason": "Banco scoperto debole (2-6): lascia che sia lui a sballare."}
    if total == 12 and dv in [4,5,6]:
        return {"action": "Stai", "reason": "12 contro banco molto debole: rischio di sballare alto."}
    if total == 11:
        return {"action": "Raddoppia" if dv != 11 else "Pesca", "reason": "11 è la mano ideale per raddoppiare: alta probabilità di arrivare a 21."}
    if total == 10:
        return {"action": "Raddoppia" if dv <= 9 else "Pesca", "reason": "10 vs banco debole: raddoppiare è matematicamente ottimale."}
    if total == 9 and dv in [3,4,5,6]:
        return {"action": "Raddoppia", "reason": "9 contro banco molto debole: buon momento per raddoppiare."}
    return {"action": "Pesca", "reason": "Mano bassa contro banco forte: pesca e speriamo bene!"}
