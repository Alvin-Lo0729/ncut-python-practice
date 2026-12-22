import math

height_of_wall = float(input("請輸入牆的高度（公尺）："))
distance_between_wall_and_ladder = float(
    input("請輸入梯子底部離牆的距離（公尺）："))
height_of_every_step_of_ladder = float(input("請輸入每一階的高度（公尺）："))

length_of_ladder = math.sqrt(
    math.pow(height_of_wall, 2) + math.pow(distance_between_wall_and_ladder, 2))

print(f'梯子長度：{length_of_ladder:.2f} 公尺')
print(f'需要 {math.ceil(height_of_wall / height_of_every_step_of_ladder)} 階')
print(
    f'無條件捨去的階數：{math.floor(height_of_wall / height_of_every_step_of_ladder)}')
