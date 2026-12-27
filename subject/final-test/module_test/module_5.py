"""
模組 實作題 5. 自訂模組 mytools：主程式（就是題目說的 main.py）

先在同一個資料夾的 mytools.py 寫好 bmi 和 is_prime，
這個檔案用 import mytools 呼叫它們，不要在這裡重寫函式。
讀入身高、體重、一個整數，印出 BMI，以及這個整數是不是質數。

輸入：
    身高(cm)：170
    體重(kg)：65
    輸入整數：97
輸出應為：
    BMI：22.5
    97 是質數
（不是質數時，印「9 不是質數」）

測試（在專案根目錄執行）：
    pytest subject/final-test/module_test/test_module_5_spec.py -v
"""
import mytools

# 在這裡寫你的程式

height = float(input("身高(cm)："))
weight = float(input("體重(kg)："))
number_1 = int(input("輸入整數："))

print(f'BMI：{mytools.bmi(height,weight):.1f}')
print(f'{number_1} {"是" if mytools.is_prime(number_1) else "不是"}質數')