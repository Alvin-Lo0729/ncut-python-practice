"""
模組 實作題 1. 兩點距離（math 模組）

讀入兩個點的座標（各一行，x、y 以空白分隔，可能有小數或負數），
寫一個函式：
    dist(x1, y1, x2, y2)  用 math 模組算出兩點的距離並回傳（不用四捨五入）
印出「距離：數值」（小數 2 位）。

距離 = √((x2 − x1)² + (y2 − y1)²)

輸入：
    點1：1 2
    點2：4 6
輸出應為：
    距離：5.00

測試（在專案根目錄執行）：
    pytest subject/final-test/module_test/test_module_1_spec.py -v
"""
import math


# 在這裡寫你的程式
def dist(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


x1, y1 = map(float, input("點1：").split())
x2, y2 = map(float, input("點2：").split())

print(f'距離：{dist(x1, y1, x2, y2):.2f}')
