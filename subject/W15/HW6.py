import statistics


def read_scores(prompt):

    return [int(x) for x in input(prompt).split()]


class_A_scores = read_scores("請輸入 A 班成績：")
class_B_scores = read_scores("請輸入 B 班成績：")

class_a_avg = statistics.mean(class_A_scores)
class_b_avg = statistics.mean(class_B_scores)

class_a_median = statistics.median(class_A_scores)
class_b_median = statistics.median(class_B_scores)

print(f'A 班：平均 {class_a_avg:.1f}，中位數 {class_a_median:.1f}')
print(f'B 班：平均 {class_b_avg:.1f}，中位數 {class_b_median:.1f}')

if class_a_avg > class_b_avg:
    print('平均較高的是 A 班')
elif class_b_avg > class_a_avg:
    print('平均較高的是 B 班')
else:
    print('兩班平均相同')
