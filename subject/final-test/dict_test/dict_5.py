"""
字典 實作題 5. 購物車結帳

price = {"apple": 30, "milk": 45, "bread": 35}。while 重複讀入品名（end 結束），
有賣才問數量，同商品數量相加；沒賣印「沒有這個商品」。
最後依加入順序印「品名 x 數量 = 小計」與「總金額：N 元」，空的就印「購物車是空的」。

輸入：
    依序輸入 apple、2、milk、1、apple、1、end（每次一行）
    問品名的提示是「請輸入品名：」，問數量的提示是「請輸入數量：」
輸出應為：
    apple x 3 = 90
    milk x 1 = 45
    總金額：135 元

測試（在專案根目錄執行）：
    pytest subject/final-test/dict_test/test_dict_5_spec.py -v
"""

price = {"apple": 30, "milk": 45, "bread": 35}

# 在這裡寫你的程式
shopping_cart = {}
while True:
    product_name = input("請輸入品名：")
    if product_name == "end":
        break
    if product_name in price:
        product_qty = int(input("請輸入數量："))
        shopping_cart[product_name] = shopping_cart.get(product_name,
                                                        0) + product_qty
    else:
        print("沒有這個商品")

if shopping_cart:
    total_amount = 0

    for name, count in shopping_cart.items():
        sub_total = count * price[name]
        total_amount += sub_total
        print(f'{name} x {count} = {sub_total}')

    print(f'總金額：{total_amount} 元')
else:
    print('購物車是空的')
