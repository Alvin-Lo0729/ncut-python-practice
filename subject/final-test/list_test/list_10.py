"""
串列 額外練習 5. 乘法三角形（二維 list）

讀入層數 n，第 i 層用 list 存 i×1、i×2…i×i，逐層印出。

輸入：
    請輸入層數：4
輸出應為：
    [1]
    [2, 4]
    [3, 6, 9]
    [4, 8, 12, 16]

測試（在專案根目錄執行）：
    pytest subject/final-test/list_test/test_list_10_spec.py -v
"""

# 在這裡寫你的程式
total_row_list=[]

level_number=int(input('請輸入層數：'))

for i in range(1,level_number+1):
    row=[]
    for j in range(i):
        row.append(i*(j+1))

    total_row_list.append(row)
for row in total_row_list:
    print(row)