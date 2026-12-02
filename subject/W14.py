
def a():
  input_string = input("請輸入抽獎號碼：").split()

  search_value = input("請輸入查詢號碼：")

  set_value = set(input_string)

  print(f"不重複號碼數：{len(set_value)}")

  print(f'排序號碼：{sorted(set_value)}')

  print(f'{search_value}{"有" if search_value in set_value else "沒有"}被抽到')

def b():
  must_subject = set(input("請輸入必修科目：").split())
  ready_subject = set(input("請輸入已修科目：").split())

  print(
    f"{"已修完所有必修" if must_subject <= ready_subject else "尚未修完必修"}")
  diff = sorted(must_subject.difference(ready_subject))
  print(f"還缺科目：{"無" if len(diff) == 0 else " ".join(diff)}")
  diff2 = sorted(ready_subject.difference(must_subject))
  print(f"多修科目：{" ".join(diff2)}")
º