def add_score(scores, name, score):
  scores[name] = score

def class_stats(scores) -> tuple[float, str, int, int]:
  higher_name_infun = ""
  higher_score_infun = 0
  score_sum = 0
  pass_count_in_fun = 0
  for name, score in scores.items():
    if score > higher_score_infun:
      higher_name_infun = name
      higher_score_infun = score
    score_sum += score
    if score >= 60:
      pass_count_in_fun += 1
  return (score_sum / len(
    scores)), higher_name_infun, higher_score_infun, pass_count_in_fun


student_number = int(input(f'請輸入學生人數：'))
scores_dic = {}
for i in range(student_number):
  student_name = input(f"請輸入第 {(i + 1)} 位學生姓名：")
  student_score = int(input(f'請輸入 {student_name} 的成績：'))
  add_score(scores_dic, student_name, student_score)

avg, higher, higher_score, pass_count = class_stats(scores_dic)

print(f'全班平均：{avg:.1f}')
print(f'最高分：{higher} {higher_score}')
print(f'及格人數：{pass_count} 人')
