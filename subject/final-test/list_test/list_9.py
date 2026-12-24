"""
串列 額外練習 4. 正負數分類

讀入一行整數，把正數、負數分別放進兩個 list，再用 count() 算出 0 有幾個。

輸入：
    請輸入數字：3 -1 0 5 -7 0
輸出應為：
    正數：[3, 5]
    負數：[-1, -7]
    零有 2 個

測試（在專案根目錄執行）：
    pytest subject/final-test/list_test/test_list_9_spec.py -v
"""

# 在這裡寫你的程式

number_list = [int(x) for x in input('請輸入數字：').split()]
positive_number=[]
negative_number=[]

for i in number_list:
    if i > 0:
        positive_number.append(i)
    elif i<0:
        negative_number.append(i)

print(f'正數：{positive_number}')
print(f'負數：{negative_number}')
print(f'零有 {number_list.count(0)} 個')

