def parking_fee(minutes, rate=30, free=30) -> int:
  if minutes - free <= 0:
    return 0

  other_min = minutes - free
  other_money = other_min // 60 + (1 if other_min % 60 > 0 else 0)
  return other_money * rate


parking_min = int(input("請輸入停車分鐘數："))
hour_rate = int(input("請輸入每小時費率："))

print(f'一般費率車資：{parking_fee(parking_min)}元')
print(f'自訂費率車資：{parking_fee(parking_min, hour_rate)}元')
print(f'自訂費率且免費 60 分鐘：{parking_fee(parking_min, hour_rate, 60)}元')
