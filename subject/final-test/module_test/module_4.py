"""
模組 實作題 4. 成績分析（statistics 模組）

讀入一行整數成績（空白分隔），
用 statistics 模組算平均與中位數（都印小數 1 位），
再用 max()、min() 找最高與最低分。

輸入：
    請輸入成績：85 72 58 95 81
輸出應為：
    平均：78.2
    中位數：81.0
    最高：95，最低：58

測試（在專案根目錄執行）：
    pytest subject/final-test/module_test/test_module_4_spec.py -v
"""
import statistics

# 在這裡寫你的程式

score_list = list(map(int, input("請輸入成績：").split()))

print(f'平均：{statistics.mean(score_list):.1f}')
print(f'中位數：{statistics.median(score_list):.1f}')
print(f'最高：{max(score_list)}，最低：{min(score_list)}')
