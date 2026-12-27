"""
函式 額外練習 1. 溫度轉換（預設參數）

寫一個函式：
    convert(t, unit="C")
        unit 是 "C"：t 是攝氏，轉成華氏
        unit 是 "F"：t 是華氏，轉成攝氏
        不給 unit 時，當成 "C"
        一次回傳兩個值：換算值（四捨五入到小數 1 位）、新單位（"F" 或 "C"）

華氏 = 攝氏 × 9 ÷ 5 + 32
攝氏 = (華氏 − 32) × 5 ÷ 9

主程式讀入溫度（可能有小數）與單位（不分大小寫，印出時用大寫），印出換算結果；
最後一行用預設參數，印出攝氏 100 度的華氏值。

輸入：
    溫度：25
    單位(C/F)：c
輸出應為：
    25.0C = 77.0F
    沸點換算：212.0F

測試（在專案根目錄執行）：
    pytest subject/final-test/function_test/test_function_6_spec.py -v
"""


# 在這裡寫你的程式
def convert(t: float, unit="C") -> tuple[float, str]:
    if unit == "C":
        return round((t * 9 / 5 + 32), 1), "F"
    else:
        return round(((t - 32) * 5 / 9), 1), "C"


temp = float(input("溫度："))
unit = input("單位(C/F)：").upper()
new_temp, new_unit = convert(temp, unit)
print(f'{temp:.1f}{unit} = {new_temp:.1f}{new_unit}')
print(f'沸點換算：{convert(100)[0]}F')
