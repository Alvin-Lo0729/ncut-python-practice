print('依序輸入', end="")
all_student_scores_list = []
for i in range(3):
    row = []
    for j in range(3):
        score = int(input(''))
        row.append(score)
    all_student_scores_list.append(row)

for i in range(len(all_student_scores_list)):
    print(f'第{(i + 1)}位學生  總分: {sum(all_student_scores_list[i])}')
º