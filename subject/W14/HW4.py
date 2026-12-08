def grade(score: int) -> str:
  if score >= 90:
    return "A"
  elif 80 <= score <= 89:
    return "B"
  elif 70 <= score <= 79:
    return "C"
  elif 60 <= score <= 69:
    return "D"
  else:
    return "F"


student_count = int(input("請輸入學生人數："))
score_dir = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}

for i in range(student_count):
  student_score = int(input(f'請輸入第 {(i + 1)} 位學生的成績：'))
  student_grade = grade(student_score)
  score_dir[student_grade] = (score_dir[student_grade]) + 1

print('各等第人數：', end='')
for g, count in score_dir.items():
  print(f'{g}:{count}', end=' ')
print()
