menu_count = int(input())
menu = {}
for i in range(menu_count):
    in_vv = input().split()
    product_name = in_vv[0]
    product_price = in_vv[1]
    menu[product_name] = int(product_price)

order_count = int(input())

un_used_count = 0
cust_price_dict = {}
product_rank = {}
for i in range(order_count):
    ii_vv = input().split()
    customer_name = ii_vv[0]
    product = ii_vv[1]
    order_count_by_person = int(ii_vv[2])
    if product not in menu.keys():
        un_used_count += 1
        continue
    price = menu[product] * order_count_by_person
    cust_price_dict[customer_name] = cust_price_dict.get(customer_name,
                                                         0) + price
    product_rank[product] = product_rank.get(product, 0) + order_count_by_person

all_price = 0
for i, v in cust_price_dict.items():
    pp = v
    if pp >= 500:
        pp = pp * 9 // 10
    all_price += pp
    cust_price_dict[i] = pp

print(f'總實收營收: {all_price}')
print(f'無效點餐筆數: {un_used_count}')
top_1_product = ""
top_1_count = 0
for i in sorted(product_rank.keys()):
    v=product_rank[i]
    if v > top_1_count:
        top_1_product = i
        top_1_count = v
if top_1_count!=0:
    print(f'最熱銷品項: {top_1_product} {top_1_count}')
else:
    print(f'最熱銷品項: 無')

member_rank = {}
for i, v in cust_price_dict.items():
    ll = list(member_rank.get(v, []))
    ll.append(i)
    member_rank[v] = ll

top_3 = []
for i in sorted(member_rank.keys(), reverse=True):

    top_3.extend(sorted(member_rank[i]))

print(f'會員消費排行:')
if top_3:
    for i in top_3:
        print(f'{i} {cust_price_dict[i]}')
else:
    print(f'None')
