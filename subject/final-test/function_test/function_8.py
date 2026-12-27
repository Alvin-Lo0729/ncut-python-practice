"""
函式 額外練習 3. 高於平均的成績

寫三個函式：
    to_list(text)       text 是一行成績（空白分隔的字串），回傳整數 list
    avg(nums)           回傳 nums 的平均（不用四捨五入）
    above(nums, limit)  回傳 nums 中「大於 limit」的成績 list（照原本的順序）

主程式讀入一行成績，印出平均（小數 1 位）和高於平均的成績（直接印出 list）。
是否高於平均，用沒有四捨五入的平均來判斷。

輸入：
    請輸入成績：60 80 70 90
輸出應為：
    平均：75.0
    高於平均：[80, 90]

測試（在專案根目錄執行）：
    pytest subject/final-test/function_test/test_function_8_spec.py -v
"""
import statistics


# 在這裡寫你的程式


def to_list(text: str) -> list[int]:
    return list(map(int, text.split()))


def avg(nums) -> float:
    return statistics.mean(nums)


def above(nums, limit) -> list[int]:
    return [x for x in nums if x > limit]


input_value = input("請輸入成績：")
list_value = to_list(input_value)
avg_value = avg(list_value)
above_list = above(list_value, avg_value)
print(f'平均：{avg_value:.1f}')
print(f'高於平均：{above_list}')
