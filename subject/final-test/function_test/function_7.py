"""
函式 額外練習 2. 等第換算（回傳多值＋集合）

寫兩個函式：
    grade(score)     score 是一個整數成績，
                     一次回傳兩個值：等第、是否及格（True / False）
                     ≥ 90 是 A、≥ 80 是 B、≥ 70 是 C、≥ 60 是 D、其餘是 F；60 分以上及格
    summary(scores)  scores 是整數成績的 list，
                     一次回傳兩個值：出現過的等第（不重複、依字母排序的 list）、不及格人數

主程式讀入一行成績（空白分隔），照輸入順序逐一印出等第，最後印總結。

輸入：
    請輸入成績：95 82 58 71 60
輸出應為：
    95 分：A（及格）
    82 分：B（及格）
    58 分：F（不及格）
    71 分：C（及格）
    60 分：D（及格）
    出現的等第：A B C D F
    不及格：1 人

測試（在專案根目錄執行）：
    pytest subject/final-test/function_test/test_function_7_spec.py -v
"""


# 在這裡寫你的程式
def grade(score) -> tuple[str, bool]:
    grade_level = ""
    if score >= 90:
        grade_level = "A"
    elif score >= 80:
        grade_level = "B"
    elif score >= 70:
        grade_level = "C"
    elif score >= 60:
        grade_level = "D"
    else:
        grade_level = "F"
    return grade_level, score >= 60


def summary(scores) -> tuple[list[str], int]:
    grade_set_in_fun = set()
    not_pass_count = 0
    for sc1 in scores:
        grade_1, is_passed = grade(sc1)
        grade_set_in_fun.add(grade_1)
        if not is_passed:
            not_pass_count += 1
    return sorted(grade_set_in_fun), not_pass_count


score_list = list(map(int, input("請輸入成績：").split()))

for sc in score_list:
    grade_str, is_pass = grade(sc)
    print(f'{sc} 分：{grade_str}（{"及格" if is_pass else "不及格"}）')

grade_set, no_pass_count = summary(score_list)

print(f'出現的等第：{" ".join(grade_set) or "無"}')
print(f'不及格：{no_pass_count} 人')
