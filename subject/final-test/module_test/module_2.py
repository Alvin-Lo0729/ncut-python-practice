"""
模組 實作題 2. 擲骰子統計（random 模組）

程式開頭先寫 random.seed(2026)（固定亂數，每次執行的結果才會一樣）。
讀入要擲幾次，每次用 random.randint(1, 6) 模擬擲一次骰子，
用字典統計 1～6 點各出現幾次（沒出現的也要印 0），
再找出出現最多的點數；次數一樣多時，取點數較小的。

輸入：
    擲幾次：10
輸出應為：
    各點次數：1:2 2:1 3:1 4:0 5:5 6:1
    最多的是 5 點

測試（在專案根目錄執行）：
    pytest subject/final-test/module_test/test_module_2_spec.py -v
"""
import random

# 在這裡寫你的程式

random.seed(2026)

throw_disc = int(input("擲幾次："))

throw_dict = {}
for i in range(1, 7):
    throw_dict[i] = 0
for i in range(throw_disc):
    random_int = random.randint(1, 6)
    throw_dict[random_int] = throw_dict[random_int] + 1

print('各點次數：', end="")
max_count = 0
max_number = 0
for number in sorted(throw_dict):
    count = throw_dict[number]
    print(f'{number}:{count}', end=" ")
    if count > max_count:
        max_count = count
        max_number = number
print("")
print(f'最多的是 {max_number} 點')
