import math

radius_of_circle = float(input("請輸入圓的半徑："))

circumference = 2 * math.pi * radius_of_circle

circle_area = math.pi * (radius_of_circle ** 2)

print(f'圓周長：{circumference:.2f}')
print(f'圓面積：{circle_area:.2f}')
