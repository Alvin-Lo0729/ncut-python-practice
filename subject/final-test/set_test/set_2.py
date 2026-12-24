"""
集合 實作題 2. 兩班選修比較

兩次 input() 讀入 A、B 班的選修科目（空白分隔，可能重複輸入）。依序印出 4 行：
兩班都有選、只有A班選、只有B班選、全部科目（共N科）。
科目依字母排序，某一項沒有科目就印「無」。

輸入：
    A班選修：AI Web DB AI
    B班選修：DB IoT Game Web
輸出應為：
    兩班都有選：DB Web
    只有A班選：AI
    只有B班選：Game IoT
    全部科目（共5科）：AI DB Game IoT Web

測試（在專案根目錄執行）：
    pytest subject/final-test/set_test/test_set_2_spec.py -v
"""

# 在這裡寫你的程式

class_a_subject_set = set(input("A班選修：").split())
class_b_subject_set = set(input("B班選修：").split())
a_and_b_subject_set = class_a_subject_set & class_b_subject_set
only_a_subject_set = class_a_subject_set - class_b_subject_set
only_b_subject_set = class_b_subject_set - class_a_subject_set
all_of_a_and_b = class_a_subject_set | class_b_subject_set

print(f'兩班都有選：{" ".join(sorted(a_and_b_subject_set)) or "無"}')

print(f'只有A班選：{" ".join(sorted(only_a_subject_set)) or "無"}')

print(f'只有B班選：{" ".join(sorted(only_b_subject_set)) or "無"}')

print(
    f'全部科目（共{len(all_of_a_and_b) or 0}科）：{" ".join(sorted(all_of_a_and_b)) or "無"}')
