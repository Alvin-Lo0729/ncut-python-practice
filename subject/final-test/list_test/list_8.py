"""
串列 額外練習 3. 去除重複但保留順序

讀入一行英文單字，不用 set，改用 list 和 in 去除重複，
並保留第一次出現的順序，再印出移除了幾個。

輸入：
    請輸入清單：pen book pen cup book pen
輸出應為：
    去重後（保留順序）：['pen', 'book', 'cup']
    共移除 3 個重複

測試（在專案根目錄執行）：
    pytest subject/final-test/list_test/test_list_8_spec.py -v
"""

# 在這裡寫你的程式

word_list=input('請輸入清單：').split()
new_word_list=[]
for k in word_list:
    if k not in new_word_list:
        new_word_list.append(k)

print(f'去重後（保留順序）：{new_word_list}')
print(f'共移除 {len(word_list)-len(new_word_list)} 個重複')

