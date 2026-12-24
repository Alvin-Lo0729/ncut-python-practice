"""
字典 額外練習 3. 成績登記

用 while 反覆輸入「姓名 分數」（輸入 end 結束），存進字典 scores。
同一個人輸入兩次時，以後面那次為準。
最後印出：
    平均：小數 1 位
    最高分：姓名 分數（平手取先輸入的人）
    及格：及格（>= 60）的人，依字母排序、用空白隔開（沒有人及格就只印「及格：」）

提示文字：「姓名 分數：」

輸入：
    姓名 分數：Amy 80
    姓名 分數：Ben 55
    姓名 分數：Cat 92
    姓名 分數：end
輸出應為：
    平均：75.7
    最高分：Cat 92
    及格：Amy Cat

測試（在專案根目錄執行）：
    pytest subject/final-test/dict_test/test_dict_8_spec.py -v
"""
import statistics as st

# 在這裡寫你的程式

student_score_dict = {}
while True:
    name_score = input('姓名 分數：')
    if name_score == 'end':
        break
    name, score = name_score.split()
    student_score_dict[name] = int(score)

avg_of_all = st.mean(list(student_score_dict.values()))
print(f'平均：{avg_of_all:.1f}')

pass_list = []

higher_name = list(student_score_dict.keys())[0]
higher_score = student_score_dict.get(higher_name, 0)
for key, value in student_score_dict.items():
    if value > higher_score:
        higher_name=key
        higher_score=value
    if value>=60:
        pass_list.append(key)

print(f'最高分：{higher_name} {higher_score}')
print(f'及格：{" ".join(sorted(pass_list))}')
