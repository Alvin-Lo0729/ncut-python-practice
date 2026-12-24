"""
元組 額外練習 2. 成績紀錄

不用輸入。用 for name, score in students 解包走訪，
印出及格名單（≥ 60，依原順序）、不及格人數、最高分的學生（同分取先出現的）。

輸入：
    （無輸入）
輸出應為：
    及格：Amy Cat Dan
    不及格人數：1
    最高分：Cat 92

測試（在專案根目錄執行）：
    pytest subject/final-test/tuple_test/test_tuple_2_spec.py -v
"""
students = (("Amy", 80), ("Ben", 55), ("Cat", 92), ("Dan", 60))

# 在這裡寫你的程式

pass_people_list=[]
not_pass_people_count=0
higher_student_name,higher_student_score=students[0]
for name,score in students:
    if score>=60:
        pass_people_list.append(name)
    else:
        not_pass_people_count+=1

    if score > higher_student_score:
        higher_student_name = name
        higher_student_score = score

print(f'及格：{" ".join(pass_people_list)}')
print(f'不及格人數：{not_pass_people_count}')
print(f'最高分：{higher_student_name} {higher_student_score}')

