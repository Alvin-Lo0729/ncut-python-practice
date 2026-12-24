scores = [[80, 90, 85], [70, 75, 80], [95, 88, 92]]

for student_index in range(len(scores)):
    score_sum = sum(scores[student_index])

    print(f'第{(student_index + 1)}位學生  總分: {score_sum}')
