"""
字典 實作題 2. 字元出現次數統計

讀入一行英文，用字典統計每個字元出現幾次（空白不算，大小寫不同），
依第一次出現的順序印出「字元: 次數」，最後印出現最多的字元（並列取先出現者）。

輸入：
    請輸入一行英文：Hi hi
輸出應為：
    H: 1
    i: 2
    h: 1
    出現最多：i（2 次）

測試（在專案根目錄執行）：
    pytest subject/final-test/dict_test/test_dict_2_spec.py -v
"""

# 在這裡寫你的程式

input_value=input('請輸入一行英文：')

input_value_list=[x for x in input_value if x != " "]
dic={}
most_alpha=input_value_list[0]
most_alpha_count=0
for x in input_value_list:
    dic[x]=dic.get(x,0)+1

for key,val in dic.items():

    if val>most_alpha_count:
        most_alpha=key
        most_alpha_count=val

for key in dic:
    print(f'{key}: {dic[key]}')

print(f'出現最多：{most_alpha}（{most_alpha_count} 次）')


