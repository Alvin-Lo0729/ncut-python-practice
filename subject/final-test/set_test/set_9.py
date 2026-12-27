"""
集合 額外練習 4. 重複 ID 檢查

用 while 反覆輸入 ID，輸入 end 結束：
    第一次出現 → 印「X 已登記」
    已經出現過 → 印「X 重複，已略過」
最後印共登記幾個 ID。

輸入（每次的提示文字都是「輸入 ID：」）：
    輸入 ID：a01
    輸入 ID：b02
    輸入 ID：a01
    輸入 ID：end
輸出應為（每輸入一次就印一行）：
    a01 已登記
    b02 已登記
    a01 重複，已略過
    共登記 2 個 ID

測試（在專案根目錄執行）：
    pytest subject/final-test/set_test/test_set_9_spec.py -v
"""

# 在這裡寫你的程式
checked_id_set = set()

while True:
    input_id = input("輸入 ID：")
    if input_id == "end":
        break
    if input_id in checked_id_set:
        print(f'{input_id} 重複，已略過')
    else:
        checked_id_set.add(input_id)
        print(f'{input_id} 已登記')

print(f'共登記 {len(checked_id_set)} 個 ID')
