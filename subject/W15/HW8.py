import random

random.seed(115)

coin_count = int(input("請輸入擲硬幣次數："))

record_of_coin = ""
record_of_same = 0
temp = ""
high_score = 0
for _ in range(coin_count):
    choice_result = random.choice("正反")
    record_of_coin += choice_result
    if len(temp) == 0:
        temp = choice_result
        record_of_same += 1
    elif temp != choice_result:
        temp = choice_result
        record_of_same = 1
    else:
        record_of_same += 1
    if record_of_same > high_score:
        high_score = record_of_same

print(f'擲硬幣紀錄：{record_of_coin}')
print(
    f'正面 {record_of_coin.count("正")} 次，反面 {record_of_coin.count("反")} 次')
print(f'最長連續相同：{high_score} 次')
