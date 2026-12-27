"""
函式 額外練習 4. 階乘與組合數

寫兩個函式：
    fact(n)        用迴圈算出 n!（n 階乘），回傳整數
                   n! = 1 × 2 × 3 × … × n，而且 0! = 1
    combine(n, r)  呼叫 fact 算出組合數 C(n, r)，回傳整數
                   C(n, r) = n! ÷ (r! × (n − r)!)

主程式讀入 n 和 r（0 ≤ r ≤ n），印出 n! 和 C(n, r)。

輸入：
    n：5
    r：2
輸出應為：
    5! = 120
    C(5,2) = 10

測試（在專案根目錄執行）：
    pytest subject/final-test/function_test/test_function_9_spec.py -v
"""


# 在這裡寫你的程式

def fact(n) -> int:
    count_value = 1
    for i in range(1, n + 1):
        count_value *= i
    return count_value


def combine(n, r) -> int:
    return fact(n) // (fact(r) * fact(n - r))


n_number = int(input("n："))
r_number = int(input("r："))

print(f'{n_number}! = {fact(n_number)}')
print(f'C({n_number},{r_number}) = {combine(n_number, r_number)}')
