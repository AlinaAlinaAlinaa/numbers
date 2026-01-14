# Входные данные: 
# Файл где каждая строка - это число.

# Нужно Записать в другой файл результаты следующих действий:

# Сумма всех чисел 
# Среднее арифметическое 
# Минимальное число 
# Максимальное число 
# Количество чисел 
import csv
numbers=0
count = 0
min_number=None
max_number=None
with open("random_numbers.csv", "r", encoding="utf-8") as f:
    for line in f:
        if line:
            numbers+= float(line)
            count += 1
            average = numbers / count
            number = float(line)
            numbers += number 
            if min_number is None or numbers < min_number:
                min_number = number
            if max_number is None or number < max_number:
                max_number = number 
            count += 1       
print('Сумма всех чисел:',numbers) 
print('Среднее арифметическое  чисел:',average)  
print('Минимальное число',min_number)  
print('Максимальное число',max_number) 
print('Количество чисел ',count)  
