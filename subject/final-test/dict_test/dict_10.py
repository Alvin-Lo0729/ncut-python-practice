"""
字典 額外練習 5. 飲料價目表

menu = {"紅茶": 30, "綠茶": 30, "奶茶": 45}。讀入品名：
    已經有 → 輸入新價格，印「品名：舊價格 -> 新價格」
    沒有   → 輸入新品價格，加進價目表，印「新增 品名」
最後印出：
    30 元以下：30 元以下（含 30）的品項，照價目表順序、用空白隔開
              （沒有就只印「30 元以下：」）
    共 N 項，平均 X 元（小數 1 位）

提示文字：
    問品名：「品名：」
    改價格：「新價格：」
    新品：  「新品價格：」

輸入：
    品名：奶茶
    新價格：40
輸出應為：
    奶茶：45 -> 40
    30 元以下：紅茶 綠茶
    共 3 項，平均 33.3 元

測試（在專案根目錄執行）：
    pytest subject/final-test/dict_test/test_dict_10_spec.py -v
"""
import statistics

menu = {"紅茶": 30, "綠茶": 30, "奶茶": 45}

# 在這裡寫你的程式

product_name = input("品名：")
product_price = 0

if product_name in menu:
    product_price = int(input("新價格："))
    print(f'{product_name}：{menu[product_name]} -> {product_price}')
    menu[product_name] = product_price
else:
    product_price = int(input("新品價格："))
    menu[product_name] = product_price
    print(f'新增 {product_name}')

lower_price_product = [pr_name for pr_name, price in menu.items() if price <= 30]
print(f'30 元以下：{" ".join(lower_price_product)}')
print(f'共 {len(menu)} 項，平均 {statistics.mean(menu.values()):.1f} 元')