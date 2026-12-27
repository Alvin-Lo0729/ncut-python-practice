"""
函式 實作題 5. 購物車結帳函式（複習字典）

用 while 反覆讀入商品與數量，商品輸入 end 結束：
    有賣的商品 → 再讀入數量，放進購物車；同一商品的數量要累加
    沒賣的商品 → 印「X 沒有賣」，不用讀數量，直接問下一個商品

寫一個函式：
    checkout(cart, prices, discount=1.0)
        cart 是購物車 {商品: 數量}、prices 是價目表 {商品: 單價}、
        discount 是折扣（不給就是 1.0，不打折），
        回傳總金額（打折後四捨五入成整數）

最後印原價與會員價（9 折）。

輸入：
    商品：pen
    數量：2
    商品：book
    數量：1
    商品：end
輸出應為：
    原價：150 元
    會員價：135 元

測試（在專案根目錄執行）：
    pytest subject/final-test/function_test/test_function_5_spec.py -v
"""

prices = {"pen": 15, "book": 120, "cup": 80}


# 在這裡寫你的程式

def checkout(cart, prices, discount=1.0):
    sum_value = 0
    for p, q in cart.items():
        sum_value += q * prices[p]
    return round(sum_value * discount)


cart_all = {}
while True:
    product = input("商品：")
    if product == "end":
        break
    if product not in prices:
        print(f'{product} 沒有賣')
    else:
        product_qty = int(input("數量："))
        cart_all[product] = cart_all.get(product,0)+product_qty

print(f'原價：{checkout(cart_all, prices)} 元')
print(f'會員價：{checkout(cart_all, prices, 0.9)} 元')
