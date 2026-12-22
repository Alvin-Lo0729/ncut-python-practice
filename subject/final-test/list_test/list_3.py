queue = ["陳先生", "林小姐", "黃先生"]

guest_name=input(f'請輸入新來客人的姓氏:')
queue.append(guest_name)
print(f'請{queue.pop(0)}入座用餐！')
print(f'目前還在外面排隊的名單：{queue}')