def discount_price(amount, rate=1.0, shipping=60) -> tuple[int, int]:
  if amount >= 1000:
    shipping = 0
  pay = int(amount * rate + 0.5)
  return pay, (0 if amount >= 1000 else shipping)


order_money = int(input(f'請輸入訂單金額：'))
member_grade = input(f'請輸入會員等級（一般/銀卡/金卡）：')

match member_grade:
  case "金卡":
    discount_rate = 0.9
  case "銀卡":
    discount_rate = 0.95
  case _:
    discount_rate = 1.0

discount_money, shipping_fee = discount_price(order_money, discount_rate)

print(f'折扣後金額：{discount_money} 元')
print(f'運費：{shipping_fee} 元')
print(f'應付總額：{discount_money + shipping_fee} 元')
