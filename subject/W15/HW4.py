import math

people = int(input("請輸入參加人數："))
per_row = int(input("請輸入每排座位數："))
need_rows = math.ceil(people / per_row)
all_sit_rows = math.floor(people / per_row)
last_rows_people = people - (all_sit_rows * per_row)

print(f'需要 {need_rows} 排')
print(f'坐滿的排數：{all_sit_rows}')
if people == 0:
    print('沒有人參加')
elif last_rows_people == 0:
    print('最後一排也坐滿')
else:
    print(
        f'最後一排坐 {last_rows_people} 人，空 {per_row - last_rows_people} 個座位')
