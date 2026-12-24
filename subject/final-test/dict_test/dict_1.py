"""
字典 實作題 1. 查詢成績

scores = {"Amy": 80, "Bob": 95, "Cindy": 70}。讀入姓名，
存在就印「姓名 的成績：分數」，不存在就印「查無此人」，不能出現 KeyError。

輸入：
    請輸入姓名：Amy
輸出應為：
    Amy 的成績：80

測試（在專案根目錄執行）：
    pytest subject/final-test/dict_test/test_dict_1_spec.py -v
"""
scores = {"Amy": 80, "Bob": 95, "Cindy": 70}

# 在這裡寫你的程式

search_name=input('請輸入姓名：')

if search_name in scores:
    print(f'{search_name} 的成績：{scores[search_name]}')
else:
    print('查無此人')