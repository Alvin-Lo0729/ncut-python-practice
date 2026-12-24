"""
串列 額外練習 1. 成績排名

讀入一行成績，用 sorted(..., reverse=True) 排出由高到低，印出前三名，
以及去掉最高與最低後的平均（小數 1 位），最後證明原本的 list 順序沒變。

輸入：
    請輸入成績：85 72 58 95 81
輸出應為：
    由高到低：[95, 85, 81, 72, 58]
    前三名：[95, 85, 81]
    去掉最高最低後平均：79.3
    原本的順序沒變：[85, 72, 58, 95, 81]

測試（在專案根目錄執行）：
    pytest subject/final-test/list_test/test_list_6_spec.py -v
"""
import statistics

# 在這裡寫你的程式

scores_list=[int(x) for x in input("請輸入成績：").split()]

desc_scores_list=sorted(scores_list,reverse=True)
print(f'由高到低：{desc_scores_list}')
print(f'前三名：{desc_scores_list[:3]}')
print(f'去掉最高最低後平均：{statistics.mean(desc_scores_list[1:-1]):.1f}')
print(f'原本的順序沒變：{scores_list}')