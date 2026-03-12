import os
from pathlib import Path
import sys

# Все, до чого можна застосувати for … in … : 
# є ітерованими (iterable) об'єктами: lists, strings, files…

# елементи списку можна прочитати один за одним використовуючи ітерацію:
# print(10*" =Ітератори= ")

my_list = [1, 2, 3] # my_list є ітерованим об'єктом.
# print(dir(iter(my_list)))
# for i in my_list:                                                       
#    print(i)

# Метод Path().iterdir() дозволяє переглядати всі файли та підкаталоги 
# в папці і повертає вміст каталогу:
# for entry in Path('.').iterdir():
#      print(entry.name)

# Метод .iterdir() створює ітератор, який перераховує файли випадковим чином.
# Оскільки iterdir() повертає ітератор, записи витягуються на вимогу, 
# Метод is_dir() повертає True, 
# якщо шлях вказує на каталог, і False в іншому випадку.
# ===================================================================
# for entry in Path.cwd().iterdir():
#    if entry.is_dir():
#          print(f"{entry.name} is a directory")

# Ітерації зручно використовувати, тому що, 
# дані можна прочитати багато разів, але вони зберігаються в пам'яті 
# й інколи це призводить до зайвих затрат ресурсів.
# ===================================================================
# Модуль Itertools містить спеціальні функції 
# для управління ітерованими об'єктами.

import itertools

# Зокрема є можливість продублювати генератор, 
# з'єднати два генератори, згрупувати значення вкладених списків тощо
# permutations генерує всі можливі перестановки елементів 
# у вхідному ітерованому об'єкті.

# Для прикладу, можливі результати кінних гонок з 4 кіньми:

horses = [1, 2, 3, 4]

'''
class permutations(
    iterable: Iterable[_T@__new__],
    r: int | None = ...
)

Return successive r-length permutations of elements in the iterable.
permutations(range(3), 2) --> (0,1), (0,2), (1,0), (1,2), (2,0), (2,1)
'''

# races = itertools.permutations(horses)
# print(races)
# # <itertools.permutations 0xb754f1dc="" at="" object="">
# print(list(itertools.permutations(horses)))

# ===================================================================
# Comprehension використовується для створення нових списків, 
# словників і наборів з існуючих ітерованих даних. 
# Comprehension перебирає вхідний контейнер даних і генерує новий контейнер.

numbers = [1, 2, 3, 4]
[number**3 for number in numbers]
# [1, 8, 27, 64]

# списковий вираз також є ітерованим.
# my_list = [x*x for x in range(3)]
# for i in my_list:
#    print(i)
# ===================================================================
# Умовний оператор може перевірити будь-який дійсний вираз. 
# <value-if-true> if <condition> else <value-if-condition-is-false>

# Найпоширенішим способом додати умовну логіку до list comprehension 
# є умова в кінці виразу:
# print([x for x in range(10) if x % 2 == 0])

# Умовні оператори дозволяють відфільтрувати непотрібні значення 
# my_list = [2, 5, -4, 6]
# output = [item for item in my_list if item < 0]  # [-4]
# print(output)
# # еквівалент циклу може виглядати так:
# output = []
# for item in my_list:
#    if item < 0:
#        output.append(item)
# print(output)

# ===================================================================
# Щоб створити лише список файлів зі списку каталогів, 
# використовуйте is_file:

# List all files in a directory using scandir()
# with os.scandir('.') as entries:
#    for entry in entries:
#       if entry.is_file():
#          print(entry.name)
# Виклик entry.is_file() для кожного елемента повертає True, 
# якщо об’єкт є файлом. 
# ===================================================================
# Код можна зробити більш лаконічним, якщо об’єднати цикл for 
# і оператор if в list comprehension:
# for file in [item for item in os.listdir('.') if os.path.isfile(item)]:
#      print(file) # step 1
# # Використання os.scandir(): 
# for file in [item for item in os.scandir('.') if os.path.isfile(item)]:
#      print(file.name)

# ===================================================================
# def factorial(n):
#     return 1 if n <= 1 else n * factorial(n - 1)
# print(factorial(14)) # 287178291200
# ===================================================================
# print(10*" =генератори= ")
# Генератори це ті ж самі ітератори, але дані можна ітерувати лише один раз.
# Це тому, що вони не зберігаються в пам'яті, а генеруються на льоту:

# my_generator = (x*x for x in range(3))
# for i in my_generator:
#    print(i)
# print(my_generator)
# print(type(my_generator))
# for i in my_generator:
#    print(i)

# Генератори використовують такий же синтаксис, як і спискові вирази, 
# окрім дужок: ( ) замість [ ].

# Ви не можете виконати for i in my_generator вдруге, 
# оскільки генератор може бути використаний лише раз: він вираховує 0, 
# тоді видаляє його з пам'яті і обчислює 1, видаляє його, обчислює 4 
# і також його видаляє, один за одним.

# Існує 2 способи створення генераторів: 
# за допомогою генераторних функцій і генераторних виразів.

# Функції-генератори повертають відкладений (лінивий) ітератор - об’єкт, 
# схожий на список, 
# проте ліниві ітератори не зберігають свій вміст у пам’яті.

# Генераторні вирази дозволяють швидко створити об’єкт генератора 
# та корисні у випадках, коли використовується розуміння списків, 
# з додатковою перевагою: можна створити їх без створення 
# та зберігання всього об’єкта в пам’яті перед ітерацією. 
# ===================================================================
# Створення об’єкту-генератора 

# nums_squared_gc = (num**2 for num in range(5))
# print(nums_squared_gc)
# # #<generator object <genexpr> at 0x107fbbc78>
# print(list(nums_squared_gc))
# # #[0, 1, 4, 9, 16]
# my_generator = (x*x for x in range(10000))
# my_lust = [x*x for x in range(10000)]
# print(sys.getsizeof(my_lust))
# print(sys.getsizeof(my_generator))

# Generator expression дозволяє створювати генератор на льоту 
# за допомогою круглих дужок

# gen_exp = (x ** 2 for x in range(10) if x % 2 == 0)
# for x in (x ** 2 for x in range(10) if x % 2 == 0):  print(x)

# використовуються круглі дужки замість квадратних.
# multiples_gen = (i for i in range(30) if i % 3 == 0)

# типи даних, що повертають list comprehension та генератор відрізняються.
# print(multiples_gen) 
# # Output: <generator object <genexpr> at 0x7fdaa8e407d8>
# list_comp = [x ** 2 for x in range(10) if x % 2 == 0]
# gen_exp = (x ** 2 for x in range(10) if x % 2 == 0)
# print(list_comp) # [0, 4, 16, 36, 64]
# print(gen_exp) # <generator object <genexpr> at 0x7f600131c410>
# my_generator = (x*x for x in range(1000))

# Генераторні вирази обчислюються ліниво, 
# тобто генератору не потрібна пам’ять для всього списку, 
# він генерує по одному елементу за раз. 

# Метод sys.getsizeof() застосовують для виміру кількості пам'яті у байтах, 
# необхідної для збереження об'єкта.
# a = [i for i in range(10)]
# print(sys.getsizeof(a)) # кількість пам'яті у байтах:
# під час створення списку Python резервує пам’ять для всього списку 
# та обчислює його на місці.

# print("Python резервує пам’ять для всього списку 
# та обчислює його на місці.")
# b = (i for i in range(10))
# print(sys.getsizeof(b))
# ===================================================================
# Генератор генеруватиме лише наступний елемент послідовності на вимогу.
# c = [i for i in range(10000)]
# print(sys.getsizeof(c)) # 87616
# d = (i for i in range(10000))
# print(sys.getsizeof(d)) # 120

# Генератор працює повільніше, бо коли елемент послідовності 
# обчислюється та повертається, контекст/стан функції має бути збережено.
 
# Наступного разу контекст/стан функції використовується для генерації 
# наступного значення. 
# Збереження і завантаження контексту/стану вимагає часу.

# my_generator = (x*x for x in range(1000))
# print(sys.getsizeof(my_generator))

# for i in my_generator:
#     print(i)
    
# for i in my_generator:
#     print(i)
    
# my_list = [x*x for x in range(1000)]
# print(sys.getsizeof(my_list))

# for i in my_list:
#     print(i)
    
# for i in my_list:
#     print(i)
    
# print(my_list)

# print(my_generator)
# ===================================================================    
# def fibo(n):
#    if n in (0,1):
#       return n
#    return fibo(n-1) + fibo(n-2)

# print([fibo(n) for n in range(100)])
# ===================================================================
# def firstn(n):
#    num = 0
#    while num < n:
#       yield num
#       num += 1

# sum_of_first_n = sum(firstn(100000000000))
# print(sum_of_first_n)

# ===================================================================
# Створення власного генератора у Python
# def createGenerator():
#     my_list = range(10)
#     for i in my_list:
#         yield i*i
        
# my_generator = createGenerator()

# for i in my_generator:
#     print(i)
# ===================================================================
# def fac(x):
#     a = 1
#     for i in range(1, x + 1):
#         a *= i
#         yield a

# for x in fac(100):
#     print(x, end=" ")
# ===================================================================
# def infinite_sequence():
#     n = 0
#     while True:
#         yield n
#         n += 1
        
# for i in infinite_sequence():
#     print(i, end=" ")

# gen = infinite_sequence()

# print(next(gen))
# print(next(gen))
# print(next(gen))
# ===================================================================
# def is_paliandrome(n):
#     if n // 10 == 0:
#         return False
#     tmp = n
#     reversed_n = 0
    
#     while tmp != 0:
#         reversed_n = (reversed_n * 10) + tmp % 10
#         tmp = tmp // 10
        
#     if n == reversed_n:
#         return True
#     else:
#         return False
    
# ===================================================================
# def infinite_paliandromes():
#     n = 0
#     while True:
#         if is_paliandrome(n):
#             i = (yield n)
#             if i is not None:
#                 n = i
#         n += 1

# gen1 = infinite_paliandromes()

# for i in gen1:
#     d = len(str(i))
#     gen1.send(10 ** d)

# for i in gen1:
#     d = len(str(i))
#     if d == 5:
#         gen1.throw(ValueError("We don't like large paliandromes"))
#     gen1.send(10 ** d)

# for i in gen1:
#     d = len(str(i))
#     if d == 5:
#         gen1.close()
#     gen1.send(10 ** d)
