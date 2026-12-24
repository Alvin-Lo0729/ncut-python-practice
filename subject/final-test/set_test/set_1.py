"""
集合 實作題 1. 名單去重

社團報名有人重複報名。用 input() 讀入一行英文名字（空白分隔），印出 4 行：
原始筆數、不重複人數、排序名單、重複報名的名字（後兩行都依字母排序）。
沒有人重複時，第 4 行印「沒有重複報名」。

輸入：
    請輸入報名名單：Amy Bob Amy Cindy Bob David
輸出應為：
    原始筆數：6
    不重複人數：4
    排序名單：Amy Bob Cindy David
    重複報名：Amy Bob

測試（在專案根目錄執行）：
    pytest subject/final-test/set_test/test_set_1_spec.py -v
"""

# 在這裡寫你的程式

sign_up_list = input("請輸入報名名單：").split()

new_set = set()
repeat_sign_up_set = set()

for name in sign_up_list:
    if name not in new_set:
        new_set.add(name)
    else:
        repeat_sign_up_set.add(name)
print(f'原始筆數：{len(sign_up_list)}')
print(f'不重複人數：{len(new_set)}')
print(f'排序名單：{" ".join(sorted(new_set))}')
if repeat_sign_up_set:
    print(f'重複報名：{" ".join(sorted(repeat_sign_up_set))}')
else:
    print('沒有重複報名')
