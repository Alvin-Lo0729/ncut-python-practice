"""
字典 實作題 4. 成績篩選（巢狀字典）

grades 字典的 value 是每個人的成績 list。讀入平均門檻，
平均 >= 門檻就印「姓名 平均」（小數 1 位）並放進 passed，
最後印「符合人數：N」；沒有人符合只印「沒有人符合」。

輸入：
    請輸入平均門檻：75
輸出應為：
    Amy 80.0
    Cindy 90.0
    符合人數：2

測試（在專案根目錄執行）：
    pytest subject/final-test/dict_test/test_dict_4_spec.py -v
"""
import statistics

grades = {
    "Amy": [80, 90, 70], "Bob": [55, 60, 58],
    "Cindy": [90, 85, 95], "David": [60, 59, 61],
}

# 在這裡寫你的程式

avg_gate = float(input('請輸入平均門檻：'))
passed_dict = {}
for name, score_list in grades.items():
    avg = statistics.mean(score_list)
    if avg >= avg_gate:
        passed_dict[name] = avg

if passed_dict:
    for name, avg_score in passed_dict.items():
        print(f'{name} {avg_score:.1f}')

    print(f'符合人數：{len(passed_dict)}')
else:
    print('沒有人符合')
