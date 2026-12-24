"""
字典 額外練習 4. 商品庫存

stock = {"pen": 10, "book": 3, "cup": 5}。
用 while 反覆輸入訂單「商品 數量」（輸入 end 結束）：
    沒賣這個商品 → 印「X 沒有賣」
    數量不夠     → 印「X 庫存不足，只剩 N」（庫存不變）
    否則         → 扣庫存，印「X 出貨 n，剩 N」
最後逐行印出全部庫存「商品: 數量」。

提示文字：「訂單（商品 數量）：」

輸入：
    訂單（商品 數量）：pen 4
    訂單（商品 數量）：book 5
    訂單（商品 數量）：mug 1
    訂單（商品 數量）：book 3
    訂單（商品 數量）：end
輸出應為：
    pen 出貨 4，剩 6
    book 庫存不足，只剩 3
    mug 沒有賣
    book 出貨 3，剩 0
    pen: 6
    book: 0
    cup: 5

測試（在專案根目錄執行）：
    pytest subject/final-test/dict_test/test_dict_9_spec.py -v
"""

stock = {"pen": 10, "book": 3, "cup": 5}

# 在這裡寫你的程式
while True:
    order_message = input('訂單（商品 數量）：')
    if order_message == 'end':
        break
    product_name, product_qty = order_message.split()

    product_qty_int_type = int(product_qty)
    if product_name not in stock:
        print(f'{product_name} 沒有賣')
        continue
    stock_qty = stock[product_name]
    if product_qty_int_type > stock_qty:
        print(f'{product_name} 庫存不足，只剩 {stock_qty}')
    else:
        stock[product_name] = stock_qty - product_qty_int_type
        print(
            f'{product_name} 出貨 {product_qty_int_type}，剩 {stock[product_name]}')

for key, value in stock.items():
    print(f'{key}: {value}')
