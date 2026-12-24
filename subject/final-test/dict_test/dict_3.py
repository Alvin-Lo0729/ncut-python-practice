"""
字典 實作題 3. 通訊錄新增與修改

phone = {"Amy": "0912345678", "Bob": "0922333444"}。讀入姓名與電話；
電話須 10 位數字且 09 開頭，否則印「電話格式錯誤」。
姓名已存在印「已更新 姓名：舊號碼 -> 新號碼」，不存在就新增並印「已新增 姓名」。
最後（不管格式對不對）逐行印出通訊錄與「共 N 筆」。

輸入：
    請輸入姓名：Amy
    請輸入電話：0911222333
輸出應為：
    已更新 Amy：0912345678 -> 0911222333
    Amy: 0911222333
    Bob: 0922333444
    共 2 筆

測試（在專案根目錄執行）：
    pytest subject/final-test/dict_test/test_dict_3_spec.py -v
"""
phone = {"Amy": "0912345678", "Bob": "0922333444"}

# 在這裡寫你的程式

name = input('請輸入姓名：')
phone_number = input('請輸入電話：')
is_valid = len(
    phone_number) == 10 and phone_number.isdigit() and phone_number.startswith(
    "09")
if is_valid:
    if name in phone:
        print(f'已更新 {name}：{phone[name]} -> {phone_number}')
    else:
        print(f'已新增 {name}')
    phone[name] = phone_number

else:
    print('電話格式錯誤')

for name_key, phone_value in phone.items():
    print(f'{name_key}: {phone_value}')

print(f'共 {len(phone)} 筆')
