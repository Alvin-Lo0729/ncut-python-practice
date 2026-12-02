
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

def c():
  action = input("請輸入操作：")
  book_list = set()
  while action != "結束":
    match action:
      case "加入":
        book_name = input("請輸入書名：")
        if book_name not in book_list:
          book_list.add(book_name)
          print(f'已加入 {book_name}')
        else:
          print(f'{book_name} 已在清單中')
      case "移除":

        book_name = input("請輸入書名：")
        if book_name in book_list:
          book_list.discard(book_name)
          print(f'已移除 {book_name}')
        else:
          print(f'{book_name} 不在清單中')
      case _:
        print(f'請輸入加入、移除或結束')

    action = input("請輸入操作：")

  print(f'清單共 {len(book_list)} 本')
  if len(book_list) > 0:
    print(f"清單：{" ".join(book_list)}")
  else:
    print(f'清單是空的')