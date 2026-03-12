# Прочитати файл data.csv:

import csv

# with open('data.csv', newline='') as myFile:
#    reader = csv.reader(myFile)
#    for row in reader:
#        print(row)
# $ python reader.py


# Модуль csv дозволяє створити діалект із специфічними характеристиками файлу CSV:

# Наприклад, ми можемо прочитати файл з іншим роздільником, таким як табуляція, крапка чи навіть пробіли (справді будь-який символ).

# csv.register_dialect('myDialect', delimiter='/', quoting=csv.QUOTE_NONE)
# with open('csvexample2.csv', newline='') as myFile:
#   reader = csv.reader(myFile, dialect='myDialect')
#   for row in reader:
#       print(row)

# ===================================================================
# Приклад створює список даних, причому кожен елемент у зовнішньому списку представляє рядок у файлі CSV. 

# myData = [[1, 2, 3], ['Good Morning', 'Good Evening', 'Good Afternoon']]
# myFile = open('csvexample3.csv', 'w')
# with myFile:
#     writer = csv.writer(myFile)
#     writer.writerows(myData)

# Об’єкт запису також підтримує інші формати CSV:

# csv.register_dialect('myDialect', delimiter='/', quoting=csv.QUOTE_NONE)
# myFile = open('csvexample4.csv', 'w')
# with myFile:
#   writer = csv.writer(myFile, dialect='myDialect')
#   writer.writerows(myData)

# ===================================================================
# Модуль csv надає допоміжні класи, які дозволяють читати/записувати 
# CSV-дані в/з об’єктів словника.

# Ми можемо створити файл CSV за допомогою словників. 

# спочатку записуємо рядок заголовка за допомогою методу writeheader(), 
# а потім пари значень за допомогою методу writerow(). 
# Позиція кожного значення в рядку вказується за допомогою мітки стовпця. 

# myFile = open('countries.csv', 'w')
# with myFile:
#     myFields = ['country', 'capital']
#     writer = csv.DictWriter(myFile, fieldnames=myFields)   
#     writer.writeheader()
#     writer.writerow({'country' : 'France', 'capital': 'Paris'})
#     writer.writerow({'country' : 'Italy', 'capital': 'Rome'})
#     writer.writerow({'country' : 'Spain', 'capital': 'Madrid'})


# файл countries.csv містить наступні дані:

# Перший рядок файлу містить назви стовпців, 
# які містять мітку для кожного стовпця даних. 
# Ці мітки необов’язкові, але, як правило, дуже корисні, 
# особливо коли вам потрібно переглядати ці дані.

# Рядки в цьому файлі містять пари значень (країна, столиця), 
# розділених комою. 

# Щоб прочитати цей файл, ми створюємо такий код:

# with open('countries.csv') as myFile: 
#    reader = csv.DictReader(myFile)
#    for row in reader:
#        print(row['country'])

# тепер ми можемо отримати доступ до стовпців кожного рядка 
# за їхньою міткою - country - row['capital'].. 

# with open('users.csv', mode='r', newline='') as csv_file:
#     csv_reader = csv.reader(csv_file)
#     # throw titles, if it's not needed
#     next(csv_reader) 
#     for row in csv_reader:
#         # row — list, ex: ['John Smith', 'Accounting', 'November']
#         print(f'{row[0]} working in dep  {row[1]}  born in month {row[2]}.')

# Ключові моменти: 

# сосіб роботи з файлами with open(...): гарантує, 
# що файл буде автоматично закрито, 
# навіть якщо в процесі виникне помилка. 

# параметр newline='' критично важливий. 
# Модуль csv самостійно керує закінченнями рядка. 
# Якщо не вказати новий рядок='', в деяких системах (наприклад, Windows)
# при записі можуть з'явитися пусті рядки, 
# а при чтенні можуть виникнути помилки. 

# csv.reader(csv_file): Створює ітератор, який ми можемо 
# використовувати в циклі для отримання рядка одного за іншим. 

# Обробка даних: csv.reader повертає кажний рядок як список рядків. 
# Це означає, що навіть якщо у файлі були числа, 
# вони будуть прочитані як '123', а не 123. 
# Вам потрібно буде самостійно перетворювати типи даних за необхідності.

# ===================================================================
# Що робити, якщо розмір файлу перевищує доступну пам’ять? 
# Функція csv_reader() відкриває файл і використовує file.read() 
# разом із .split(), щоб додати кожен рядок як окремий елемент до списку: 

# def csv_reader(file_name):
#     file = open(file_name)
#     result = file.read().split("\n")
#     return result

# csv_gen = csv_reader("some_csv.txt")
# row_count = 0

# for row in csv_gen:
#     row_count += 1
#     print(f"Row count is {row_count}")

# Якщо розмір файлу перевищує доступну пам’ять, 
# буде згенеровано виключення MemoryError, 
# бо  file.read().split() завантажує все в пам’ять одночасно, 
# викликаючи помилку MemoryError.

# Нове визначення csv_reader():

# def csv_reader(file_name):
#     for row in open(file_name, "r"):
#         yield row


# Можна визначити генераторний вираз та використовувати генератор 
# без виклику функції:

# csv_gen = (row for row in open('file_name'))
# Це більш стислий спосіб створення списку csv_gen. 


# ===================================================================
file_name = 'data.csv'
lines = (line for line in open(file_name))

list_line = (s.rstrip().split(',') for s in lines)

cols = next(list_line)

company_dicts = (dict(zip(cols, data)) for data in list_line)

founding = (
    int(company_dict['raisedAmt'])
    for company_dict in company_dicts 
    if company_dict['round'] == 'a'
)

total_series_a = sum(founding)

print(f"Total series A: ${total_series_a}")
