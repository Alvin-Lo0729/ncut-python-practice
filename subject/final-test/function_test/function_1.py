"""
函式 實作題 1. BMI 計算函式

讀入身高（公分）與體重（公斤），寫兩個函式：
    bmi(h, w)  h 是身高（公分）、w 是體重（公斤），
               回傳 BMI（四捨五入到小數 1 位）
    level(b)   b 是 BMI，回傳等級：
               < 18.5 過輕、18.5～< 24 正常、24～< 27 過重、≥ 27 肥胖
剛好 24.0 算過重；用四捨五入後的值判斷等級。

BMI = 體重（公斤）÷ 身高（公尺）的平方

輸入（可能有小數）：
    請輸入身高(公分)：170
    請輸入體重(公斤)：65
輸出應為：
    BMI：22.5
    等級：正常

測試（在專案根目錄執行）：
    pytest subject/final-test/function_test/test_function_1_spec.py -v
"""


# 在這裡寫你的程式
def bmi(h: float, w: float) -> float:
    return round((w / (h ** 2))*10000, 1)


def level(bmi: float) -> str:
    if bmi < 18.5:
        return "過輕"
    elif 18.5 <= bmi < 24.0:
        return "正常"
    elif 24.0 <= bmi < 27.0:
        return "過重"
    else:
        return "肥胖"


height = float(input("請輸入身高(公分)："))
weight = float(input("請輸入體重(公斤)："))
bmi_value = bmi(height, weight)
print(f'BMI：{bmi_value}')
print(f'等級：{level(bmi_value)}')
