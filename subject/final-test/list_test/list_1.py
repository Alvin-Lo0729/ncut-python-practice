numbers = [12, 7, 24, 15, 8, 3]
sum_value = 0
for number in numbers:
    if number % 2 == 0:
        sum_value = sum_value + number

print(f"偶數總合為:{sum_value}")
