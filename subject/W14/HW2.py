

def fare(km:float,night=False)->int:
  total_pay = 105 if night else 85
  if km <=1.25:
    return total_pay
  km2=km-1.25
  count_number_value=km2//0.2+ (1 if km2%0.2 > 0 else 0)
  return int(total_pay+(count_number_value*5))




km_value=float(input('請輸入搭乘公里數：'))
envi=input("請輸入時段（日/夜）：")

if km_value>0 and (envi=="夜" or envi=="日"):
  print(f'日間車資：{fare(km_value)} 元')

  if envi == "夜":
    print(f'夜間車資：{fare(km_value, True)} 元')
else:
  print(f'輸入錯誤，請重新輸入')