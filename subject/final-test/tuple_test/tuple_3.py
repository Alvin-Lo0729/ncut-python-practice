"""
元組 額外練習 3. 數字搜尋

讀入一行整數存成 tuple，再讀入要找的數字。印出「共 N 個數字，反轉後：…」；
找得到印出現次數和第一次出現的索引，找不到印「找不到 X」。

輸入：
    請輸入數字：3 5 3 8 3
    要找的數字：3
輸出應為：
    共 5 個數字，反轉後：(3, 8, 3, 5, 3)
    3 出現 3 次，第一次在索引 0

測試（在專案根目錄執行）：
    pytest subject/final-test/tuple_test/test_tuple_3_spec.py -v
"""

# 在這裡寫你的程式

number_tuple = tuple(map(int, input("請輸入數字：").split()))
search_number = int(input("要找的數字："))

print(f'共 {len(number_tuple)} 個數字，反轉後：{number_tuple[::-1]}')

if search_number in number_tuple:
    print(
        f'{search_number} 出現 {number_tuple.count(search_number)} 次，第一次在索引 {number_tuple.index(search_number)}')
else:
    print(f'找不到 {search_number}')
