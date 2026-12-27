"""
函式 實作題 2. 判斷質數函式

寫一個函式：
    is_prime(n)  n 是質數回傳 True，不是回傳 False
讀入起始、結束，印出範圍內（含頭尾）所有質數與個數；
沒有質數時，只印「範圍內沒有質數」。

質數：大於 1 的整數，而且只能被 1 和自己整除。

輸入：
    起始：10
    結束：30
輸出應為：
    質數：11 13 17 19 23 29
    共 6 個

測試（在專案根目錄執行）：
    pytest subject/final-test/function_test/test_function_2_spec.py -v
"""


# 在這裡寫你的程式

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for k in range(2, n):
        if n % k == 0:
            return False
    return True


start_value = int(input("起始："))
end_value = int(input("結束："))

prime_numbers_list = []
for i in range(start_value, end_value + 1):
    if is_prime(i):
        prime_numbers_list.append(i)
if prime_numbers_list:
    print(f'質數：{" ".join(map(str, prime_numbers_list))}')
    print(f'共 {len(prime_numbers_list)} 個')
else:
    print('範圍內沒有質數')
