import random

random_seed = int(input("請輸入亂數種子："))
random.seed(random_seed)
card_for_every_player = int(input("請輸入每位玩家發幾張牌："))
deck = []
for color in ['黑桃', '紅心', '方塊', '梅花']:
    for number_value in ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J',
                         'Q', 'K']:
        deck.append(color + number_value)

player1_card_list = []
player2_card_list = []
random.shuffle(deck)
for i in range(card_for_every_player):
    player1_card_list.append(deck.pop(0))
for i in range(card_for_every_player):
    player2_card_list.append(deck.pop(0))

print(f'玩家 1：{" ".join(player1_card_list)}')
print(f'玩家 2：{" ".join(player2_card_list)}')
print(f'牌堆剩下 {len(deck)} 張')
