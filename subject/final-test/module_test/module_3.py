"""
模組 實作題 3. 猜數字遊戲（random 模組）

程式開頭先寫 random.seed(15)（固定亂數，答案會是 27，方便檢查），
電腦用 random.randint(1, 100) 出題，玩家一直猜，直到猜中為止：
    比答案大 → 印「太大了」
    比答案小 → 印「太小了」
    猜中     → 印「答對了！共猜 N 次」並結束（猜中的那次也要算）

輸入（每次的提示文字都是「猜 1~100：」）：
    猜 1~100：50
    猜 1~100：25
    猜 1~100：37
    猜 1~100：27
輸出應為（每猜一次就印一行）：
    太大了
    太小了
    太大了
    答對了！共猜 4 次

測試（在專案根目錄執行）：
    pytest subject/final-test/module_test/test_module_3_spec.py -v
"""
import random

# 在這裡寫你的程式
random.seed(15)

number_1 = random.randint(1, 100)
guess_count = 0
while True:
    number_x = int(input("猜 1~100："))
    guess_count += 1
    if number_x > number_1:
        print('太大了')
    elif number_x < number_1:
        print('太小了')
    else:
        print(f'答對了！共猜 {guess_count} 次')
        break

