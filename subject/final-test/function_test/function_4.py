"""
函式 實作題 4. 密碼強度檢查函式

寫一個函式：
    check(pw)  檢查密碼 pw，一次回傳兩個值：強度、缺少的規則（list）

4 條規則（名稱與順序）：長度≥8、大寫、小寫、數字
    長度≥8：至少 8 個字
    大寫、小寫、數字：至少各有一個
強度：符合 4 項為「強」、3 項為「中」、0～2 項為「弱」

主程式讀入密碼，第 1 行印強度，第 2 行印缺少的規則（以「、」分隔）；
全部符合時，第 2 行印「缺少：無」。

輸入：
    請輸入密碼：hello2025
輸出應為：
    強度：中
    缺少：大寫

測試（在專案根目錄執行）：
    pytest subject/final-test/function_test/test_function_4_spec.py -v
"""


# 在這裡寫你的程式
def check(pw: str) -> tuple[str, list[str]]:
    stroung_count = 0
    stroung_desc = ""
    less_list_value = []
    if len(pw.strip()) >= 8:
        stroung_count += 1
    else:
        less_list_value.append("長度≥8")
    if any(char.isupper() for char in pw):
        stroung_count += 1
    else:
        less_list_value.append("大寫")
    if any(char.islower() for char in pw):
        stroung_count += 1
    else:
        less_list_value.append("小寫")
    if any(char.isdigit() for char in pw):
        stroung_count += 1
    else:
        less_list_value.append("數字")

    if 0 <= stroung_count <= 2:
        stroung_desc = "弱"
    elif stroung_count == 3:
        stroung_desc = "中"
    else:
        stroung_desc = "強"

    return stroung_desc, less_list_value


input_value = input("請輸入密碼：")
stroung, less_list = check(input_value)

print(f'強度：{stroung}')
print(f'缺少：{"、".join(less_list) or "無"}')
