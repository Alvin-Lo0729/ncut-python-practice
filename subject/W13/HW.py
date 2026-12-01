def a():
  data = {"Amy": 85, "Bob": 92, "Cindy": 78, "David": 90}
  searched_student_name = input("請輸入學生名字")

  score = data.get(searched_student_name)

  if score is not None:
    print(f"{searched_student_name}的分數為{score}")
  else:
    print("Not Found")


def b():
  score = {"Amy": 80, "Bob": 95, "Cindy": 70}
  action_count = int(input("請輸入要操作的指令次數"))

  for x in range(action_count):
    action_and_value = input("請輸入操作的步驟與內容").split()
    action = action_and_value[0]

    match action.upper():
      case "ADD":
        name = action_and_value[1]
        value = int(action_and_value[2])
        score[name] = value
      case "GET":
        name = action_and_value[1]
        student_score = score.get(name)
        if student_score is not None:
          print(f"{name}:{student_score}")
        else:
          print("Not Found")
      case "DEL":
        name = action_and_value[1]
        if score.get(name) is not None:
          print("Deleted")
          del score[name]
        else:
          print("Not Found")
      case "COUNT":
        print(f"學生數量為：{len(score)}")
      case _:
        print("請輸入正確的指令")

def c():
  action_number = int(input("請輸入操作次數"))
  sell_list = {}
  for x in range(action_number):
    input_value = input("請輸入商品名稱跟銷售數量").split()
    name = input_value[0]
    value = int(input_value[1])
    if name in sell_list.keys():
      sell_list[name] += value
    else:
      sell_list[name] = value

  max_product_name = ""
  max_product_sell_count = 0

  for name, value in sell_list.items():

    if value > max_product_sell_count:
      max_product_name = name
      max_product_sell_count = value
    print(f'{name}:{value}')

  print(f"總銷售數量:{sum(sell_list.values())}")
  print(f"Max {max_product_name}:{max_product_sell_count}")
