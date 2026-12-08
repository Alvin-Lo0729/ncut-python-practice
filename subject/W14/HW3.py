def rectangle(width: float | int, height: float | int) -> tuple[float, float]:
  return width * height, (height + width) * 2


width1 = float(input("請輸入長方形的寬："))
height1 = float(input("請輸入長方形的高："))
area, perimeter = rectangle(width1, height1)
print(f'面積：{area:.2f}')
print(f'周長：{perimeter:.2f}')
if width1 == height1:


  print(f'這是一個正方形')
else:
  print(f'這不是正方形')
