register_set = set(input("").split())
sing_up_set = set(input("").split())
vip_set = set(input("").split())

mul1 = register_set & sing_up_set
no_come_set = register_set - sing_up_set
curi1 = sing_up_set - register_set
vip_comming = register_set & vip_set &sing_up_set
print(f'已報到人數: {len(mul1)}')
if no_come_set:
    print(f'未報到名單: {" ".join(sorted(no_come_set))}')
else:
    print('未報到名單: None')

if curi1:
    print(f'未報名異常名單: {" ".join(sorted(curi1))}')
else:
    print('未報名異常名單: None')

print(f'已到場VIP人數: {len(vip_comming)}')
