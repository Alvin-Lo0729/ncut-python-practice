"""
集合 額外練習 1. 樂透對獎

讀入自選號碼與開獎號碼（各一行、空白分隔）。
自選號碼有重複時，只印「號碼重複，請重新輸入」；
否則印「中 N 個」與「中獎號碼：…」（由小到大，沒中印「無」）。

輸入：
    你的號碼：3 8 15 22 31 40
    開獎號碼：8 9 22 31 33 41
輸出應為：
    中 3 個
    中獎號碼：8 22 31

測試（在專案根目錄執行）：
    pytest subject/final-test/set_test/test_set_6_spec.py -v
"""

# 在這裡寫你的程式

your_number_list = input('你的號碼：').split()
your_number_set = set(your_number_list)
open_number = set(input('開獎號碼：').split())

if len(your_number_set) != len(your_number_list):
    print('號碼重複，請重新輸入')
else:
    muti_number = your_number_set & open_number
    print(f'中 {len(muti_number)} 個')

    print(
        f'中獎號碼：{" ".join(map(str, sorted(map(int, muti_number)))) or "無"}')
