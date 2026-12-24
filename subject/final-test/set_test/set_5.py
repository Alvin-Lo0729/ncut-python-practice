"""
集合 實作題 5. 標籤搜尋（複習字典）

tags 是字典：key 是商品名稱，value 是這個商品的標籤「集合」。
用 while 反覆 input() 讀入標籤，輸入 end 結束。每輸入一個標籤就印一行：
    有商品有這個標籤 → 商品：…（商品名稱依字母排序，空白分隔）
    都沒有           → 沒有商品有這個標籤

輸入（每次一個）：
    請輸入標籤：office
    請輸入標籤：food
    請輸入標籤：end
輸出應為：
    商品：laptop pen
    沒有商品有這個標籤

測試（在專案根目錄執行）：
    pytest subject/final-test/set_test/test_set_5_spec.py -v
"""
tags = {"pen": {"office", "cheap"},
        "laptop": {"office", "tech"},
        "phone": {"tech", "gift"},
        "mug": {"gift", "cheap"}}

# 在這裡寫你的程式

while True:
    input_tag_name = input('請輸入標籤：')
    if input_tag_name == 'end':
        break

    product_set_for_tag = set()
    for product, product_tags in tags.items():
        if input_tag_name in product_tags:
            product_set_for_tag.add(product)
    if product_set_for_tag:
        print(
            f'商品：{" ".join(sorted(product_set_for_tag))}')
    else:
        print('沒有商品有這個標籤')
