"""
字典 額外練習 2. 通訊錄查詢

book = {"Amy": "0912-111-222", "Bob": "0933-444-555"}。
用 while 反覆輸入姓名（輸入 end 結束）：
    有這個人 → 印「姓名 的電話：電話」
    沒有這個人 → 請使用者輸入電話，新增進通訊錄，印「已新增 姓名」
最後印「共查詢 N 次，通訊錄有 M 人」（輸入 end 不算一次查詢）。

提示文字：
    問姓名：「查詢姓名：」
    問電話：「查無 姓名，請輸入電話新增：」

輸入：
    查詢姓名：Amy
    查詢姓名：Eva
    查無 Eva，請輸入電話新增：0955-666-777
    查詢姓名：Eva
    查詢姓名：end
輸出應為：
    Amy 的電話：0912-111-222
    已新增 Eva
    Eva 的電話：0955-666-777
    共查詢 3 次，通訊錄有 3 人

測試（在專案根目錄執行）：
    pytest subject/final-test/dict_test/test_dict_7_spec.py -v
"""
book = {"Amy": "0912-111-222", "Bob": "0933-444-555"}

# 在這裡寫你的程式
search_count = 0
while True:
    name = input('查詢姓名：')
    if name == 'end':
        break
    if name not in book:
        phone_by_name = input(f'查無 {name}，請輸入電話新增：')
        book[name] = phone_by_name
        print(f'已新增 {name}')
    else:
        print(f'{name} 的電話：{book[name]}')
    search_count += 1
print(f'共查詢 {search_count} 次，通訊錄有 {len(book)} 人')
