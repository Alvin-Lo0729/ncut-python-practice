register_set = set(input().split())
sign_in_set = set(input().split())
vip_set = set(input().split())

checked_in_set = register_set & sign_in_set
no_come_set = register_set - sign_in_set
unregistered_set = sign_in_set - register_set
vip_coming = checked_in_set & vip_set

print(f'已報到人數: {len(checked_in_set)}')

print(f'未報到名單: {" ".join(sorted(no_come_set)) or "None"}')

print(f'未報名異常名單: {" ".join(sorted(unregistered_set)) or "None"}')

print(f'已到場VIP人數: {len(vip_coming)}')
