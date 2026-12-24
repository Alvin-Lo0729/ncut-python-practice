"""
集合 實作題 4. 共同字母

兩次 input() 讀入英文單字，不分大小寫。依序印出 4 行：
共同字母、只在第1個、只在第2個（都依字母排序，沒有就印「無」）；
最後一行：沒有共同字母印「兩個單字沒有共同字母」，否則印「共同字母有 N 個」。

輸入：
    第1個單字：apple
    第2個單字：Grape
輸出應為：
    共同字母：a e p
    只在第1個：l
    只在第2個：g r
    共同字母有 3 個

測試（在專案根目錄執行）：
    pytest subject/final-test/set_test/test_set_4_spec.py -v
"""

# 在這裡寫你的程式

first_word_set = set(input('第1個單字：').lower())
second_word_set = set(input('第2個單字：').lower())
first_word_and_second_word_set = first_word_set & second_word_set
print(
    f'共同字母：{" ".join(sorted(first_word_and_second_word_set)) or "無"}')
print(
    f'只在第1個：{" ".join(sorted((first_word_set - second_word_set))) or "無"}')
print(
    f'只在第2個：{" ".join(sorted((second_word_set - first_word_set))) or "無"}')
if first_word_and_second_word_set:
    print(f'共同字母有 {len(first_word_and_second_word_set)} 個')
else:
    print('兩個單字沒有共同字母')
