"""
集合 額外練習 2. 母音檢查

讀入一行英文（不分大小寫），找出用到哪些母音、哪些沒用到（都依字母順序）；
五個都有時，第 2 行改印「五個母音全都有」。

輸入：
    請輸入一行英文：Hello World
輸出應為：
    用到的母音：e o
    沒用到：a i u

測試（在專案根目錄執行）：
    pytest subject/final-test/set_test/test_set_7_spec.py -v
"""

# 在這裡寫你的程式


sentence_set = set(input("請輸入一行英文：").lower())
vowel_set = set("aeiou")
used_vowel = sentence_set & vowel_set
not_use_vowel = vowel_set - used_vowel

print(f'用到的母音：{" ".join(sorted(used_vowel))}')
if not not_use_vowel:
    print("五個母音全都有")
else:
    print(f'沒用到：{" ".join(sorted(not_use_vowel))}')
