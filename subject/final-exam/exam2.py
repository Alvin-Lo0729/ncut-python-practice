import statistics

student_number = int(input(""))
student_id_name = {}
student_id_score_list = {}
chi_list = []
eng_list = []
math_list = []
not_pass_id = []
id_score_avg_dict = {}
for i in range(student_number):
    student_data_list = input("").split()
    student_id = student_data_list[0]
    student_name = student_data_list[1]
    student_chi_score = int(student_data_list[2])
    student_eng_score = int(student_data_list[3])
    student_math_score = int(student_data_list[4])
    chi_list.append(student_chi_score)
    eng_list.append(student_eng_score)
    math_list.append(student_math_score)
    if student_chi_score < 60 or student_eng_score < 60 or student_math_score < 60:
        not_pass_id.append(i)

    personal_avg = statistics.mean(
        [student_chi_score, student_eng_score, student_math_score])
    ll = list(id_score_avg_dict.get(personal_avg, []))
    ll.append(i)
    id_score_avg_dict[personal_avg] = ll

    student_id_name[student_id] = student_name
    student_id_score_list[student_id] = [student_chi_score, student_eng_score,
                                         student_math_score]

top_3 = []
for i in sorted(id_score_avg_dict.keys(), reverse=True):
    if len(top_3) >= 3:
        break
    top_3.extend(sorted(id_score_avg_dict[i]))
top_3 = top_3[:3]
print(
    f'各科平均: 國文 {statistics.mean(chi_list):.2f} 英文 {statistics.mean(eng_list):.2f} 數學 {statistics.mean(math_list):.2f}')
not_pass_list = []
for i in sorted(not_pass_id):
    not_pass_list.append(f'{i}({student_id_name[i]})')

print(f'不及格名單: {" ".join(not_pass_list) or "None"}')

print('前三名:')
for i in range(1, len(top_3) + 1):
    top3_id_value = top_3[i - 1]
    score_list = student_id_score_list[top3_id_value]
    student_chi_score = int(score_list[0])
    student_eng_score = int(score_list[1])
    student_math_score = int(score_list[2])

    print(
        f'{i}. {top3_id_value} {student_id_name[top3_id_value]} {statistics.mean([student_chi_score, student_eng_score, student_math_score]):.2f}')
