"""
模組 實作題 5. 自訂模組 mytools：模組檔（主程式是 module_5.py）

寫兩個函式：
    bmi(h, w)    h 是身高（公分）、w 是體重（公斤），回傳 BMI（四捨五入到小數 1 位）
    is_prime(n)  n 是質數回傳 True，不是回傳 False

最底下用 if __name__ == "__main__": 寫測試，
印出「測試」、bmi(170, 65) 的結果、is_prime(7) 的結果，中間各一個空格。

直接執行 mytools.py 會印出：
    測試 22.5 True
被 module_5.py import 時，不會印出任何東西。
"""


# 在這裡寫你的程式
def bmi(h, w):
    return round((w / (h ** 2)) * 10000, 1)


def is_prime(n: int):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


if __name__ == "__main__":
    print(f'測試 {bmi(170, 65)} {is_prime(7)}')
