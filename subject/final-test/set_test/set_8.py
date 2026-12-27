"""
集合 額外練習 3. 共同好友與推薦

讀入兩人的好友名單（各一行、空白分隔），印出：
    共同好友（含人數）、
    可以推薦給小明的人（小華有、小明沒有）、
    可以推薦給小華的人（小明有、小華沒有）。
名字都依字母順序；沒有人時，冒號後面印「無」。

輸入：
    小明的好友：Amy Bob Cat
    小華的好友：Bob Dan Cat Eva
輸出應為：
    共同好友（2 人）：Bob Cat
    可以推薦給小明：Dan Eva
    可以推薦給小華：Amy

測試（在專案根目錄執行）：
    pytest subject/final-test/set_test/test_set_8_spec.py -v
"""

# 在這裡寫你的程式

ming_friends = set(input("小明的好友：").split())
hua_friends = set(input("小華的好友：").split())
common_friends = ming_friends & hua_friends
print(
    f'共同好友（{len(common_friends)} 人）：{" ".join(sorted(common_friends)) or "無"}')

suggest_to_ming = hua_friends - ming_friends
print(
    f'可以推薦給小明：{" ".join(sorted(suggest_to_ming)) or "無"}')
suggest_to_hua = ming_friends - hua_friends
print(
    f'可以推薦給小華：{" ".join(sorted(suggest_to_hua)) or "無"}')
