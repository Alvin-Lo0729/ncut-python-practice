import random
random.seed(2026)

number_count = int(input('請輸入抽獎箱中的號碼數量：'))
people = int(input("請輸入要抽出的中獎人數："))

if number_count < 1 or (people < 0 or people > number_count):
    print('輸入錯誤，請重新輸入')
else:
    box = list(range(1, number_count + 1))
    pot_list = []
    for _ in range(1, people + 1):
        value = random.choice(box)
        pot_list.append(value)
        box.remove(value)

    print(f'中獎號碼（抽出順序）：{" ".join(map(str, pot_list))}')
    print(f'中獎號碼（由小到大）：{" ".join(map(str, sorted(pot_list)))}')
    print(f'剩下的號碼：{" ".join(map(str, box)) if len(box) > 0 else "無"}')
