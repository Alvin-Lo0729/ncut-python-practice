import math

area_value = int(input(f'請輸入要粉刷的面積（平方公尺）：'))
coverage = int(input(f'請輸入每桶油漆可粉刷的面積（平方公尺）：'))

if area_value < 0 or coverage < 0:
  print('請重新輸入')
else:
  bottle_count = math.ceil(area_value / coverage)
  print(f'需要 {bottle_count} 桶油漆')
  print(
      f'粉刷完會剩下 {((bottle_count * coverage) - area_value):.1f} 平方公尺的油漆量')
