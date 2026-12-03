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


def d():
  club_A = set(input("請輸入社團A：").split())
  club_B = set(input("請輸入社團B：").split())
  club_C = set(input("請輸入社團C：").split())

  triple_join_people = sorted(club_A & club_B & club_C)
  at_least_two = (club_A & club_B) | (club_B & club_C) | (club_A & club_C)
  one_club_joiner = sorted((club_A | club_B | club_C) - at_least_two)

  print(
      f'三個社都參加：{" ".join(triple_join_people) if len(triple_join_people) > 0 else "無"}')

  print(
      f'只參加一社：{" ".join(one_club_joiner) if len(one_club_joiner) > 0 else "無"}')

  print(
      f'至少參加兩社：{" ".join(sorted(at_least_two)) if len(at_least_two) > 0 else "無"}')


def e():
  enroll = {
    "Python": {"Amy", "Bob", "Cindy", "David"},
    "Java": {"Bob", "Eva", "David"},
    "DB": {"Amy", "David", "Frank"},
    "PE": {"Gina", "Hank"}
  }

  while True:
    input_subject_1 = input("請輸入第1門課：")
    if input_subject_1 == "end":
      break
    if input_subject_1 not in enroll.keys():
      print(f'沒有這門課')
      continue
    input_subject_2 = input("請輸入第2門課：")
    if input_subject_2 not in enroll.keys():
      print(f'沒有這門課')
      continue

    subject_1 = enroll[input_subject_1]
    subject_2 = enroll[input_subject_2]

    common_student = sorted(subject_1 & subject_2)
    only_1_subject_student = sorted(subject_1 - subject_2)
    only_2_subject_student = sorted(subject_2 - subject_1)

    print(
        f'共同修課：{" ".join(common_student) if len(common_student) > 0 else "無"}')
    print(f'只修第1門：{" ".join(only_1_subject_student)}')
    print(f'只修第2門：{" ".join(only_2_subject_student)}')
    if len(common_student) > 0:
      print(f'共同學生有：{len(common_student)}人')
    else:
      print(f'兩門課沒有共同學生')


first_meeting = set(input(f'請輸入上午場：').split())
second_meeting = set(input(f'請輸入下午場：').split())

have_two_meeting = first_meeting & second_meeting
only_one_meeting= first_meeting ^ second_meeting

print(f'兩場都報名：{" ".join(have_two_meeting) if len(have_two_meeting)>0 else "無"}')
if len(only_one_meeting)>0:
  print(
    f'只報名一場的有{len(only_one_meeting)}人')
else:
  print(f"只報名一場：無")
  print(f"兩場報名名單相同")


