"""
元組 額外練習 1. 座標距離

用兩次 input() 讀入兩個點的座標（x 和 y 以空白分隔），各自存成 tuple，
解包後算出兩點距離（四捨五入到小數 2 位）。依序印出兩個點的 tuple 與距離。

輸入：
    第1點(x y)：0 0
    第2點(x y)：3 4
輸出應為：
    第1點：(0.0, 0.0)
    第2點：(3.0, 4.0)
    距離：5.0

測試（在專案根目錄執行）：
    pytest subject/final-test/tuple_test/test_tuple_1_spec.py -v
"""

# 在這裡寫你的程式

p1=tuple(map(float,input('第1點(x y)：').split()))
p2=tuple(map(float,input('第2點(x y)：').split()))

print(f'第1點：{p1}')
print(f'第2點：{p2}')
x1,y1=p1
x2,y2=p2
dis=((x2-x1)**2+(y2-y1)**2)**0.5
print(f'距離：{round(dis,2)}')