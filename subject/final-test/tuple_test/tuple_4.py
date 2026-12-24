"""
元組 額外練習 4. 座標去重（tuple＋集合）

用 while 反覆輸入座標「x y」（end 結束），每個座標存成 tuple 放進集合，
最後印出輸入幾個、不重複幾個，並依序（由小到大）印出所有不重複座標。

輸入：
    依序輸入 1 2、0 0、1 2、3 1、end（每次一行）
    提示文字是「輸入座標(x y)：」
輸出應為：
    共輸入 4 個，不重複 3 個
    (0, 0)
    (1, 2)
    (3, 1)

測試（在專案根目錄執行）：
    pytest subject/final-test/tuple_test/test_tuple_4_spec.py -v
"""
# 在這裡寫你的程式
loc_set=set()
input_count=0
while True:
    input_value1=input('輸入座標(x y)：')
    if input_value1=='end':
        break
    loc=tuple(map(int,input_value1.split()))
    loc_set.add(loc)
    input_count+=1

new_loc_list=sorted(loc_set)

print(f'共輸入 {input_count} 個，不重複 {len(new_loc_list)} 個')
for x in new_loc_list:
    print(x)


