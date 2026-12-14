def analyze(text: str) -> tuple[int, int, int, int]:
  text_list = text.split()
  word_count = len(text_list)
  number_count = 0
  alpha_count = 0
  vowel_count = 0
  for word in text_list:
    for letter in word:
      if letter.isalpha():
        alpha_count += 1
        if letter.lower() in 'aeiou':
          vowel_count += 1
      elif letter.isdigit():
        number_count += 1

  return word_count, alpha_count, vowel_count, number_count


def longest_word(text: str) -> str:
  text_list = text.split()
  longest_word1 = ""
  for word in text_list:
    if len(word) > len(longest_word1):
      longest_word1 = word
  return longest_word1


input_str = input("請輸入一行文字：").strip()

if len(input_str) == 0:
  print(f'沒有輸入任何單字')
else:
  analyze_return_value = analyze(input_str)
  longest_word_return_value = longest_word(input_str)
  print(f'單字數：{analyze_return_value[0]}')
  print(f'英文字母：{analyze_return_value[1]} 個，其中母音 {analyze_return_value[2]} 個')
  print(f'數字字元：{analyze_return_value[3]} 個')
  print(f'最長單字：{longest_word_return_value}')


