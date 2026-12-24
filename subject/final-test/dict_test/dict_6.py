"""
字典 額外練習 1. 單字計數

讀入一行英文句子（不分大小寫），用字典統計每個單字出現幾次，
依字母順序印出，最後印出最常出現的單字（平手取句子裡先出現的）。

輸入：
    請輸入句子：the cat and the dog and THE bird
輸出應為：
    and: 2
    bird: 1
    cat: 1
    dog: 1
    the: 3
    最常出現：the（3 次）

測試（在專案根目錄執行）：
    pytest subject/final-test/dict_test/test_dict_6_spec.py -v
"""

# 在這裡寫你的程式
word_list=input('請輸入句子：').split()
word_dict={}
for word in word_list:
    lower_word=word.lower()
    word_dict[lower_word]=word_dict.get(lower_word,0)+1

for key in sorted(word_dict):
    value=word_dict[key]
    print(f'{key}: {value}')

most_show_word=word_list[0].lower()
most_show_count=word_dict[most_show_word]
for key,value in word_dict.items():
    if value>most_show_count:
        most_show_word=key
        most_show_count=value
print(f'最常出現：{most_show_word}（{most_show_count} 次）')

