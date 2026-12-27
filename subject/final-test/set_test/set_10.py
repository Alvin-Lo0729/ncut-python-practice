"""
集合 額外練習 5. 複選題批改

正確答案放在 answer。讀入學生選的答案（空白分隔，不分大小寫），印出：
    選對、選錯、漏選（大寫，依字母順序；沒有時，冒號後面印「無」）
和正確答案完全相同時，最後再多印一行「全對！」。

輸入：
    你的答案：a c b
輸出應為：
    選對：A C
    選錯：B
    漏選：D

測試（在專案根目錄執行）：
    pytest subject/final-test/set_test/test_set_10_spec.py -v
"""

answer = {"A", "C", "D"}

# 在這裡寫你的程式

student_answer = set(input("你的答案：").upper().split())

current_choice = answer & student_answer

print(f'選對：{" ".join(sorted(current_choice)) or "無"}')
print(f'選錯：{" ".join(sorted(student_answer - current_choice)) or "無"}')
print(f'漏選：{" ".join(sorted(answer - student_answer)) or "無"}')
if  student_answer == answer:
    print("全對！")
