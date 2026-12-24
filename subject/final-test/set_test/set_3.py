"""
集合 實作題 3. 簽到系統

students = {"Amy", "Bob", "Cindy", "David", "Eva"}。
用 while 反覆 input() 讀入名字，輸入 end 結束。每輸入一個名字就印一行：
    不在名單     → X 不在名單中
    已經簽到過   → X 已經簽到過了
    其他         → X 簽到成功
結束後印「已到 N 人」與「未到：…」（依字母排序，全到印「未到：無」）。

輸入（每次一個）：
    請輸入名字：Amy
    請輸入名字：Bob
    請輸入名字：Amy
    請輸入名字：Frank
    請輸入名字：Cindy
    請輸入名字：end
輸出應為：
    Amy 簽到成功
    Bob 簽到成功
    Amy 已經簽到過了
    Frank 不在名單中
    Cindy 簽到成功
    已到 3 人
    未到：David Eva

測試（在專案根目錄執行）：
    pytest subject/final-test/set_test/test_set_3_spec.py -v
"""
students = {"Amy", "Bob", "Cindy", "David", "Eva"}

# 在這裡寫你的程式

sign_in_set = set()

while True:
    student_name = input('請輸入名字：')
    if student_name == 'end':
        break
    if student_name not in students:
        print(f'{student_name} 不在名單中')
    elif student_name in sign_in_set:
        print(f'{student_name} 已經簽到過了')
    else:
        sign_in_set.add(student_name)
        print(f'{student_name} 簽到成功')

print(f'已到 {len(sign_in_set)} 人')
print(f'未到：{" ".join(sorted(students - sign_in_set)) or "無"}')
