"""
函式 額外練習 5. 迴文判斷（預設參數）

迴文：正著讀和倒著讀都一樣，例如 level。

寫兩個函式：
    reverse_word(w)                     回傳反轉後的字串
    is_palindrome(w, ignore_case=True)  是迴文回傳 True，不是回傳 False
        ignore_case 是 True  → 不分大小寫（不給時就是這種）
        ignore_case 是 False → 分大小寫

主程式讀入一個單字，印出反轉結果，以及兩種判斷的結果。

輸入：
    請輸入單字：Level
輸出應為：
    反轉：leveL
    迴文（不分大小寫）：True
    迴文（分大小寫）：False

測試（在專案根目錄執行）：
    pytest subject/final-test/function_test/test_function_10_spec.py -v
"""


# 在這裡寫你的程式

def reverse_word(w: str) -> str:
    return w[::-1]


def is_palindrome(w: str, ignore_case=True) -> bool:
    if ignore_case:
        return w.lower() == reverse_word(w.lower())
    else:
        return w == reverse_word(w)


word = input("請輸入單字：")
reverse_word_d = reverse_word(word)
print(f'反轉：{reverse_word_d}')
print(f'迴文（不分大小寫）：{is_palindrome(word)}')
print(f'迴文（分大小寫）：{is_palindrome(word,False) }')
