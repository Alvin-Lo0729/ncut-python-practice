"""
函式 實作題 3. 成績統計函式

寫一個函式：
    stats(scores)  scores 是整數成績的 list，
                   一次回傳三個值：最高分、最低分、平均（四捨五入到小數 1 位）
主程式讀入成績（空白分隔），用三個變數拆包接住 stats 的回傳值並印出，
再印不及格（< 60）的人數。

輸入：
    請輸入成績：85 72 58 95 81
輸出應為：
    最高分：95，最低分：58
    平均：78.2
    不及格：1 人

測試（在專案根目錄執行）：
    pytest subject/final-test/function_test/test_function_3_spec.py -v
"""
import statistics


# 在這裡寫你的程式
def stats(scores: list[int]) -> tuple[int, int, float]:
    return max(scores), min(scores), round(statistics.mean(scores),1)


score_list = list(map(int, input("請輸入成績：").split()))
hi, lo, avg = stats(score_list)
not_pass = [x for x in score_list if x < 60]

print(f'最高分：{hi}，最低分：{lo}')
print(f'平均：{avg:.1f}')
print(f'不及格：{len(not_pass)} 人')
