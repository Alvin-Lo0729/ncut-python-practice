"""
元組 額外練習 5. 學生紀錄查詢

讀入姓名，用 for n, s in records 解包找出這個人的所有分數，轉成 tuple 印出，
並印最高與最低；找不到印「查無此人」。

輸入：
    請輸入姓名：Amy
輸出應為：
    Amy 共 2 筆：(80, 70)
    最高 80，最低 70

測試（在專案根目錄執行）：
    pytest subject/final-test/tuple_test/test_tuple_5_spec.py -v
"""
records = (("Amy", 80), ("Ben", 55), ("Cat", 92), ("Amy", 70))

# 在這裡寫你的程式
search_name=input('請輸入姓名：')
scores=[]
for name,score in records:
    if search_name==name:
        scores.append(score)


if scores :
    print(f'{search_name} 共 {len(scores)} 筆：{tuple(scores)}')
    print(f'最高 {max(scores)}，最低 {min(scores)}')
else:
    print('查無此人')