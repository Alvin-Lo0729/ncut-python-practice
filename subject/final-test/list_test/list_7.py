"""
串列 額外練習 2. 矩陣列、行、對角線總和

a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]。
印出每一列的總和、每一行的總和，以及左上到右下的對角線總和。

輸入：
    （無輸入）
輸出應為：
    第1列總和：6
    第2列總和：15
    第3列總和：24
    第1行總和：12
    第2行總和：15
    第3行總和：18
    對角線總和：15

測試（在專案根目錄執行）：
    pytest subject/final-test/list_test/test_list_7_spec.py -v
"""
a = [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]

# 在這裡寫你的程式
row_sum = [0]*len(a)
column_sum = [0]*len(a[0])
diagonal_sum = 0
for i in range(len(a)):
    for j in range(len(a[i])):
        row_sum[i] = row_sum[i] + a[i][j]
        column_sum[j] = column_sum[j]  + a[i][j]
        if i == j:
            diagonal_sum += a[i][j]
for i in range(len(row_sum)):
    print(f'第{(i + 1)}列總和：{row_sum[i]}')

for i in range(len(column_sum)):
    print(f'第{(i + 1)}行總和：{column_sum[i]}')

print(f'對角線總和：{diagonal_sum}')
