def c_to_f(c:float) -> float :
  return ((c*9)/5)+32


first_c_number=float(input("請輸入第 1 個攝氏溫度："))
second_c_number=float(input("請輸入第 2 個攝氏溫度："))

first_f_number=c_to_f(first_c_number)
second_f_number=c_to_f(second_c_number)

print(f'{first_c_number:.1f}度C = {first_f_number:.1f}度F ')
print(f'{second_c_number:.1f}度C = {second_f_number:.1f}度F ')


if second_c_number> first_c_number:
  print(f'第 2 個溫度比較高')
elif second_c_number==first_c_number:
  print(f'兩個溫度一樣高')
else:
  print(f'第 1 個溫度比較高')