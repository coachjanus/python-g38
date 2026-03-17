# 
# Можна призначити функцію змінній і далі використовувати цю змінну так само, як і саму функцію:
# def func():
#    print("I am function func()!")
# func()
# another_name = func # створює нове посилання на func() під назвою another_name.
# another_name() # можна викликати функцію за назвою, func або another_name

# def foo():
#     print('I am foo function')
    
# foo()
# bar = foo
# bar()

# Цей лямбда-вираз визначає безіменну функцію, яка приймає рядок і повертає реверс рядка

# print(lambda s: s[::-1]) # <function <lambda> at 0x7fef8b452e18>

# У цьому випадку список параметрів складається з одного параметра s.
# s[::-1] - це зріз, що повертає символи з s у зворотному порядку.

# Якщо об’єкт можна викликати за допомогою оператора об'єкт(), цей об’єкт є callable: 

# Щоб перевірити, чи можна викликати об’єкт, можна скористатися вбудованою функцією callable(об'єкт). Функція callable повертає True, якщо об’єкт можна викликати, інакше повертає False.

# лямбда-вираз є callable функцією - значення, яке повертає лямбда-вираз, можна викликати.

# Усі вбудовані функції можна викликати. Наприклад, print, len, even callable.

# print(callable(print))
# print(callable(12))

# # Визначені користувачем функції, або лямбда, можна викликати:
def add(a, b):
   return a + b
# print(callable(add)) # Правда
# print(callable(lambda x: x*x)) # Правда
# # Вбудовані методи, такі як a_str.upper, a_list.append, можна викликати. Наприклад:
# str = 'Python Callable'
# print(callable(str.upper)) # Правда
# print(callable(lambda s: s[::-1])) # True
# print(lambda s: s[::-1])
# print(callable(lambda s: s[::-1]))

# Об’єкт, створений лямбда-виразом, є функцією першого порядку, як і будь-який інший об’єкт у Python. Ви можете призначити його змінній, а потім викликати функцію, використовуючи це ім’я:

# reverse = lambda s: s[::-1]

# print(reverse("I am a string")) # 'gnirts a ma I'

# # визначення функції reverse():
# def reverse(s):
#   return s[::-1]

# # Виклики поводяться однаково.
# print(reverse("I am a string")) # 'gnirts a ma I'
# # Лямбда-вираз зазвичай має список параметрів, що не є обов’язково.# лямбда-функція для обчислення середнього трьох чисел.
# print((lambda x1, x2, x3: (x1 + x2 + x3) / 3)(9, 6, 6)) # 7.0

# # Можна визначити лямбда-функцію без параметрів:
# forty_two_producer = lambda: 42
# print(forty_two_producer() / 3) # 14.0
# # Повернене значення лямбда-виразу може бути лише одним виразом.

# # Лямбда-вираз не може містити такі оператори, як assignment або return, а також керуючі структури, такі як for, while, if, else або def.
# # Якщо оператор return містить кілька значень, тоді Python пакує їх і повертає як кортеж:
# def func(x):
#   return x, x ** 2, x ** 3
# print(func(3)) #(3, 9, 27)
# # This implicit tuple packing doesn’t work with an lambda function: (lambda x: x, x ** 2, x ** 3)(3)
# # <stdin>:1: SyntaxWarning: 'tuple' object is not callable; perhaps you missed a comma?
# # Проте можна повернути кортеж з лямбда-функції, явно позначивши кортеж дужками.
# print((lambda x: (x, x ** 2, x ** 3))(3)) # (3, 9, 27)
# # також можна повернути список або словник з лямбда-функції:
# print((lambda x: [x, x ** 2, x ** 3])(3)) # [3, 9, 27]
# print((lambda x: {1: x, 2: x ** 2, 3: x ** 3})(3)) # {1: 3, 2: 9, 3: 27}
# print((lambda x1, x2, x3:(x1 + x2 + x3)) / 3)(8, 7, 6) # 7.0
# def fn(x):
#     return x, x**2, x**3

# print(fn(4))
# print((lambda x: (x, x**2, x**3))(4))
# print((lambda x: [x, x**2, x**3])(4))
# print((lambda x: {1:x, 2:x**2, 3:x**3})(4))


# ==================================================
# композиція функції

# Можна передати функцію іншій функції як аргумент:

def inner():
  print("I am function inner()!")

def outer(function):
  function()

# outer(inner) # inner() як аргумент(параметр) функції outer()
# Це відомо як композиція функції. Коли функція передається іншій функції, функцію-аргумент іноді називають зворотним викликом, оскільки зворотний виклик внутрішньої функції може змінити поведінку зовнішньої функції.

def inner():
    print("I'm inner function")
    
def outer(fn):
    print("I'm oter function")
    fn()

# outer(inner)

# Прикладом функції зворотного виклику є функція sorted(), що сортує список у лексичному порядку:
animals = ["ferret", "vole", "dog", "gecko"]
# sorted(animals) #['dog', 'ferret', 'gecko', 'vole']
# # Функція sorted() приймає додатковий ключовий аргумент, який визначає функцію зворотного виклику, що може служити ключем сортування, наприклад, можна сортувати за довжиною рядка:
# sorted(animals, key=len) # ['dog', 'vole', 'gecko', 'ferret']
# # Необов’язковий аргумент reverse визначає сортування у зворотному порядку.
# sorted(animals, key=len, reverse=True) # ['ferret', 'gecko', 'vole', 'dog']
# Можна визначити власну функцію зворотного виклику, яка змінює значення len():
# def reverse_len(s):
#   return -len(s)
# sorted(animals, key=reverse_len) # ['ferret', 'gecko', 'vole', 'dog']
# # Функція sorted() не змінює послідовність, а повертає нову відсортовану.
# print("повертає нову відсортовану послідовність: ", sorted(animals, reverse=True))
# print("повертає новий відсортований рядок: ", sorted("qwerty"))
# У Python можна виконати сортування списку на місці за допомогою методу sort():
a = [10,3,4,1,9]
# print("первинний список: ", a)
# print("відсортований список: ", sorted(a)) # [1, 3, 4, 9, 10]
# b = ["-10","30","hello", "True", "4", "1","Світ", "9"]
# print("відсортований список: ", sorted(b)) # 
# print(a.sort()) # [1, 3, 4, 9, 10]
# print(a)  
# # Якщо елементи списку є вкладеними списками, то сортування буде відбуватися за першими елементами вкладених списків, в разі матриці - за першим стовпцем:
a = [[12,101],[2,200],[18,99]]
# a.sort() # [[2, 200], [12, 101], [18, 99]]
# print(a) 
# # Якщо потрібно відсортувати не по першому стовпцю, можна вказати аргумент у вигляді функції.
def sort_col(i):
  return i[1]
# a.sort(key=sort_col) # [[2, 200], [12, 101], [18, 99]]
# print(a)
# a.sort(key=lambda x: x[0]) # Можна використовувати lambda-функцію

# a.sort(key=lambda x: x[1]) # [[18, 99], [12, 101], [2, 200]]
# print(a)
# a = [(1, 2), (4, 1), (9, 10), (13, -3)]
# a.sort(key=lambda x: x[1])  # [(13, -3), (4, 1), (1, 2), (9, 10)]
# print(a)


# animals = ['ferret', 'vole', 'dog', 'cat', 'gecko']

# print(sorted(animals))

# print(sorted(animals, key=len))

# print(sorted(animals, key=len, reverse=True))


# def revers_len(s):
#     return -len(s)

# print(sorted(animals, key=revers_len))

# a = [10, 3, 4, 1, 9]
# a.sort()
# print(a)

b = [
    [12, 101],
    [2, 200],
    [8, 99]
]
# b.sort()
# print(b)

# def sort_col(i):
#     return i[1]

# b.sort(key=sort_col)
# print(b)

# b.sort(key=lambda x: x[0])
# print(b)

# b.sort(key=lambda x: x[1])
# print(b)

# ==================================================

# Функції вищого порядку приймають одну або кілька функцій в якості аргументів  або повертають одну або кілька функцій.
def outer(): # outer() визначає локальну функцію inner().
  def inner():
        print("I am function inner()!")
  return inner   # Function outer() returns function inner()

# function = outer() # значення, що повертається з outer(), призначається змінній.
# print(function) # <function outer.<locals>.inner at 0x7f18bc85faf0>
# # Після цього можна викликати inner()
# function() # I am function inner()!
# # Можна навіть не застосовувати проміжного function
# outer()() # I am function inner()!


# ==================================================
# Функція filter(function, iterable) застосовує функцію-аргумент function до кожного значення  у вхідному ітераторі iterable 
# та повертає новий ітератор з тими елементами, які пройшли фільтрацію. 
# Перший аргумент function має бути об’єктом функції - потрібно передати функцію, не викликаючи її за допомогою пари круглих дужок, Ця функція повертає True або False відповідно до умови і відіграє роль функції фільтрації, оскільки надає критерії для фільтрації небажаних значень з вхідного ітерованого елемента та збереження значень у результуючому ітерованому об’єкті. Термін небажані значення відноситься до тих значень, які мають значення false, коли filter() обробляє їх.
# Другий аргумент може містити будь-який ітерований об’єкт,  такий як список, кортеж або набір. Він також може містити об’єкти генератора та ітератора.  filter() приймає лише одну ітерацію. Результатом є об’єкт фільтра, що є ітератором, який видає значення на вимогу,  сприяючи стратегії ледачого оцінювання. Функція не змінює вихідний iterable.

# filter(function, iterable)
numbers = [-2, -1, 0, 1, 2]
# Щоб створити предикат, можна використовувати лямбда або функцію користувача:

# Виклик filter() відфільтровує від’ємні числа та 0.
# positive_numbers = filter(lambda n: n > 0, numbers)
# print(positive_numbers) # <filter object at 0x7f3632683610>
# print(list(positive_numbers)) # [1, 2]

# Визначення функції is_positive(), яка отримує число як аргумент і повертає True, якщо число більше за 0, в іншому випадку повертає False.
def is_positive(n):
  return n > 0

# Виклик filter() застосовує is_positive() до кожного значення в списку,відфільтровуючи від’ємні числа.
# Оскільки filter() повертає ітератор, потрібно викликати list(), щоб створити остаточний список.
# print(list(filter(is_positive, numbers))) # [1, 2]


# потрібно обробити список цілих чисел і створити новий список, що містить парні числа.
numbers = [1, 3, 10, 45, 6, 50]

def extract_even(numbers):
    even_numbers = []
    for n in numbers:
        if n % 2 == 0: # Умовний оператор відіграє роль фільтра, та перевіряє кожне парне число.
            even_numbers.append(n)  
    return even_numbers

# print(extract_even(numbers))


# ви можете виконати ті самі обчислення без використання явного циклу:



# def is_even(number):
#     return number % 2 == 0  # Filtering condition
# list(filter(is_even, numbers)) # [10, 6, 50]
# print(list(filter(is_even, numbers)))
# list(filter(is_even, range(10))) # filter() повертає ітератор, необхідно викликати list, який створює список.
# print(list(filter(is_even, range(100))))
# print(list(filter(lambda x: x % 2 == 0, range(10)))) # [0, 2, 4, 6, 8]
# print([x for x in range(11) if x%2 == 0]) # Реалізація, що використовує генератор списку

# filter() дозволяє фільтрувати елементи з iterable-об'єкта на основі оцінки заданої функції:
# filter(<f>, <iterable>) застосовує функцію <f> до кожного елемента <iterable> і повертає ітератор, що дає всі елементи, для яких результат функції <f> є правдивим. І навпаки, відфільтровує всі елементи, для яких результат функції <f> є хибним.
def greater_than_100(x):
  return x > 100
# list(filter(greater_than_100, [1, 111, 2, 222, 3, 333])) # [111, 222, 333]
# list(filter(lambda x: x > 100, [1, 111, 2, 222, 3, 333])) # функцію можна замінити лямбда-виразом
# animals = ["cat", "Cat", "CAT", "dog", "Dog", "DOG", "emu", "Emu", "EMU"]
# print(list(filter(lambda x: 'o' in x, ['cat', 'dog', 'cow']))) # ['dog', 'cow']
# def all_caps(s):
#   return s.isupper()
# list(filter(all_caps, animals)) # ['CAT', 'DOG', 'EMU']
# list(filter(lambda s: s.isupper(), animals)) # ['CAT', 'DOG', 'EMU']
# print(list(filter(lambda x: x % 3 == 0, [2, 18, 9, 22, 17, 24, 8, 12, 27]))) # список усіх елементів кратних 3.

# print(list(filter(lambda x: x > 50 , range(100))))

# animals = ['ferret', 'vole', 'dog', 'cat', 'gecko']

# print(list(filter(lambda x: 'o' in x, animals)))
# Функція is_prime() приймає ціле число як аргумент і повертає True, якщо число є простим, і False в іншому випадку.
import math

def is_prime(n):
  if n <= 1:
      return False
  for i in range(2, int(math.sqrt(n)) + 1):
      if n % i == 0:
          return False
  return True
# виклик filter() повертає всі прості числа в діапазоні від 1 до 50.
# print(list(filter(is_prime, range(1, 51)))) # [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

# import math

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

# print(list(filter(is_prime, range(1, 51))))

import statistics as st

data = [10, 8, 10, 8, 2, 7, 9, 1, 45, 9, 6, 9, 100]
# Середнє значення є досить популярним вимірюванням центральної тенденції та часто є першим підходом до аналізу набору даних. Середнє значення дає швидке уявлення про центр або розташування даних.

# У деяких випадках середнє значення не є достатньо хорошим показником  центральної тенденції для даної вибірки. Викиди є одним із елементів, які впливають на точність середнього значення. Викиди – це точки даних, які суттєво відрізняються від інших спостережень у вибірці чи сукупності. Крім цього, у статистиці для них немає єдиного математичного визначення.

# Однак у нормально розподілених вибірках викиди часто визначаються як точки даних, які лежать більше ніж на два стандартних відхилення від вибіркового середнього. Тепер припустімо, що у вас є нормально розподілена вибірка з деякими викидами, які впливають на середню точність.  Викиди - це неправильні дані. Можна використовувати кілька функцій із модуля статистики разом із filter() для очищення даних.

# mean = st.mean(data)

# # The mean before removing outliers
# print(mean)
# (function) def mean(data: Iterable[_NumberT@mean]) -> _NumberT@mean
# Return the sample arithmetic mean of data.

# mean([1, 2, 3, 4, 4])
# 2.8
# from fractions import Fraction as F
# mean([F(3, 7), F(1, 21), F(5, 3), F(1, 3)])
# Fraction(13, 21)
# from decimal import Decimal as D
# mean([D("0.5"), D("0.75"), D("0.625"), D("0.375")])
# Decimal('0.5625')

# stdev = st.stdev(data)
# # Return the square root of the sample variance.
# # See variance for arguments and other details.
# # >>> stdev([1.5, 2.5, 2.5, 2.75, 3.25, 4.75])
# # 1.0810874155219827
# low = mean - 2 * stdev
# high = mean + 2 * stdev 
# clean_data = list(filter(lambda x: low <= x <= high, data))
# print(clean_data)
# print(st.mean(clean_data))


sample = [10, 8, 10, 8, 2, 7, 9, 3, 34, 9, 5, 9, 25]

# mean = st.mean(sample) # The mean before removing outliers
# print(mean) # 10.692307692307692

# stdev = st.stdev(sample)
# low = mean - 2 * stdev
# high = mean + 2 * stdev

# clean_sample = list(filter(lambda x: low <= x <= high, sample))
# print(clean_sample) # [10, 8, 10, 8, 2, 7, 9, 3, 9, 5, 9, 25]
# # The mean after removing outliers
# print(st.mean(clean_sample)) # 8.75 
# # dev(data)
# low = mean - 2*stdev
# high = mean + 2*stdev

# real_data = list(filter(lambda x: low <= x <= high, data))
# print(real_data)
# print(st.mean(real_data))

# Знайти паліндромні слова у списку рядків. Слово-паліндром читається як назад, так і вперед. Типовими прикладами є «мадам»
def is_palindrome(word):
 # змінюєте оригінальне слово і зберігає його в reversed_word.
 reversed_word = "".join(reversed(word))
 # повертає результат порівняння обох слів на рівність.
 return word.lower() == reversed_word.lower()

# is_palindrome("Racecar") # True
# is_palindrome("Python") # False

# Ось як ви можете використовувати filter() для виконання важкої роботи:
words = ("filter", "Ana", "hello", "world", "madam", "racecar")
# list(filter(is_palindrome, words))# ['Ana', 'madam', 'racecar']


# ==================================================

# Функція map(<function>, iterable[, iterable1, ..., iterableN]) по черзі застосовує аргумент-функцію <function> до кожного елемента в iterable. Функція map() повертає об’єкт-ітератор. 
# Аргументи:
# <function> містить функцію перетворення. Ця функція має приймати стільки аргументів, скільки ітерацій ви передаєте в map().
# iterable містить об’єкт-ітератор, можна надати кілька об’єктів, але необов’язково.
# Функція map() застосовує <function> до кожного елемента в iterable, щоб перетворити його на інше значення з додатковими функціями. map() генерує кожен перетворений елемент на вимогу. 
# Синтаксис виклику map() для одного ітератора виглядає так: map(<f>, <iterable>)
# map(<f>, <iterable>) повертає ітератор, який є результатом застосування функції <f> до кожного елемента <iterable>.


# print(list(map(lambda x: x.upper(), animals)))

# txns = [1.09, 23.56, 57.66, 4.66, 6.78]

# TAX_RATE = .08

# def price_with_tax(tx):
#     return tx * (1 + TAX_RATE)

# final_prices = map(price_with_tax, txns)

# print(list(final_prices))

# Функція reverse() приймає рядковий аргумент і повертає його реверс, використовуючи механізм нарізки рядків [::-1]:
def reverse(s):
  return s[::-1]
# reverse("I am a string") # 'gnirts a ma I'

# Якщо є список рядків, можна використовувати map() для застосування reverse() до кожного елемента списку:

# animals = ["cat", "dog", "hedgehog", "gecko"]
# iterator = map(reverse, animals)
# Iterator # <map object at 0x7fd3558cbef0>


# Функція map() повертає не список. а ітератор, який називається об’єктом-map. Щоб отримати значення з ітератора, потрібно або перебрати його, або використати list():
# iterator = map(reverse, animals)
# for i in iterator:
#   print(i)
# iterator = map(reverse, animals)
# list(iterator) # ['tac', 'god', 'gohegdeh', 'okceg']

# # можете використати анонімну лямбда-функцію:
# animals = ["cat", "dog", "hedgehog", "gecko"]
# iterator = map(lambda s: s[::-1], animals)
# list(iterator) # ['tac', 'god', 'gohegdeh', 'okceg']
# list(map(lambda s: s[::-1], ["cat", "dog", "hedgehog", "gecko"])) # ['tac', 'god', 'gohegdeh', 'okceg']
# Якщо iterable містить елементи, які не підходять для вказаної функції, тоді Python викликає виняток: list(map(lambda s: s[::-1], ["cat", "dog", 3.14159, "gecko"]))
# Traceback (most recent call last):
#   File "<stdin>", line 1, in <module>
#   File "<stdin>", line 1, in <lambda>
# TypeError: 'float' object is not subscriptable
# У цьому випадку лямбда-функція очікує рядкового аргументу, який вона намагається розділити. Другий елемент у списку, 3.14159, є об’єктом float, який не можна розділити. Тому виникає TypeError.

# str.join() об’єднує рядки з ітерованого елемента, розділених вказаним рядком:
# "+".join(["cat", "dog", "hedgehog", "gecko"]) # 'cat+dog+hedgehog+gecko'

# Це добре працює, якщо об’єкти в списку є рядками.Якщо ні, то str.join() викликає виняток TypeError:  "+".join([1, 2, 3, 4, 5])
# Можна створити новий список, який містить рядкові представлення чисел у вихідному списку за допомогою циклу for. Потім ви можете передати новий список у .join():
# strings = []
# for i in [1, 2, 3, 4, 5]:
#   strings.append(str(i))

# # Strings # ['1', '2', '3', '4', '5']
# "+".join(strings) # '1+2+3+4+5'

# Однак, оскільки map() застосовує функцію до кожного об’єкта списку по черзі, це часто може усунути потребу в явному циклі. У цьому випадку ви можете використовувати map(), щоб застосувати str() до об’єктів списку перед їх приєднанням:
# "+".join(map(str, [1, 2, 3, 4, 5])) # '1+2+3+4+5'
# Функція map() використовується для перетворення списку. Передана функція викликається для кожного елемента в оригінальному списку та створюється новий список.  В цьому випадку для кожного елемента вираховується 2 * x + 10.

# print(list(map(lambda x: x * 2 + 10, foo))) # [14, 46, 28, 54, 44, 58, 26, 34, 64]
# print(list(map(lambda x: x.upper(), ['cat', 'dog', 'cow']))) # ['CAT', 'DOG', 'COW']

# sentence = 'It is raining cats and dogs'
# words = sentence.split()
# print(words) # ['It', 'is', 'raining', 'cats', 'and', 'dogs']
# lengths = map(lambda word: len(word), words)
# print(list(lengths)) # [2, 2, 7, 4, 3, 4]
# # розрахувати ціну після оподаткування:

# txns = [1.09, 23.56, 57.84, 4.56, 6.78]
# TAX_RATE = .08
# def get_price_with_tax(txn):
#   return txn * (1 + TAX_RATE)
# final_prices = map(get_price_with_tax, txns)
# list(final_prices)
# [1.1772000000000002, 25.4448, 62.467200000000005, 4.9248, 7.322400000000001]
# Потрібно обчислити квадратне значення всіх парних чисел у заданому списку. У цьому випадку ви можете використати filter() для вилучення парних чисел, а потім map() для обчислення квадратичних значень:
numbers = [1, 3, 10, 45, 6, 50]

def is_even(number):
  return number % 2 == 0

# even_numbers = list(filter(is_even, numbers))
# even_numbers # [10, 6, 50]

# list(map(lambda n: n ** 2, even_numbers)) # [100, 36, 2500]
# list(map(lambda n: n ** 2, filter(is_even, numbers))) # [100, 36, 2500]
# Є ще одна форма map(), яка приймає більше одного ітерованого аргументу:
# map(<f>, <iterablei> , <iterable₂>, ..., <iterableₙ>) - map застосовує <f> до елементів  у кожному <iterablei> паралельно та повертає ітератор, який дає результати. Кількість аргументів <iterablei>, указаних у map(), має збігатися  з кількістю аргументів, які очікує <f>. <f> діє на перший елемент кожного <iterablei>,  і цей результат стає першим елементом, який повертає ітератор. Потім <f> діє на другий елемент у кожному <iterablei>,  і він стає другим отриманим елементом і так далі.
def f(a, b, c):
  return a + b + c
# list(map(f, [1, 2, 3], [10, 20, 30], [100, 200, 300])) # [111, 222, 333]
# Відповідно, для map() є три ісписки [1, 2, 3], [10, 20, 30] і [100, 200, 300].
# Перший повернутий елемент є результатом застосування f() до першого елемента  в кожному списку: f(1, 10, 100). Другим поверненим елементом є f(2, 20, 200), а третім – f(3, 30, 300)
# Значення, яке повертає map(), є ітератором, який дає список [111, 222, 333].
# ви можете замінити f() на лямбда-функцію:
# list( map( (lambda a, b, c: a + b + c),  [1, 2, 3],  [10, 20, 30], [100, 200, 300]))


# ==================================================

# Функція reduce(function, iterable, initial)
# Аргументи: 
# function повинна приймати два аргументи. 
# iterable - ітерація.
# initial(необов’язковий аргумент) містить початкове значення. 
# Виклик reduce() починається із застосування function до перших двох елементів з iterable. 
# reduce обчислює перший кумулятивний результат (акумулятор) Потім reduce() використовує накопичувач і третій елемент в iterable  для обчислення наступного кумулятивного результату. Процес триває, доки функція не поверне єдине значення. Функція буде викликана n-1 раз, якщо список містить n елементів. 
# Щоб використовувати reduce(), вам потрібно імпортувати його з модуля functools.
from functools import reduce
# reduce() застосовує функцію до елементів ітерації по два одночасно,
# print(reduce(lambda x, y: x + y, [2, 18, 9, 22, 17, 24, 8, 12, 27])) # 139
# print(reduce(lambda acc, x: f'{acc} | {x}', ['cat', 'dog', 'cow'])) #'cat | dog | cow'
# reduce(lambda acc, pair: acc + pair[0], [(1, 'a'), (2, 'b'), (3, 'c')], 0) # 6
# Найпростіший виклик reduce() приймає одну функцію та одну ітерацію:

def f(x, y):
  return x + y
# reduce() повертає результат 15 зі списку [1, 2, 3, 4, 5]:
# reduce(f, [1, 2, 3, 4, 5]) # 15

# sum() повертає суму числових значень у ітерації:
# sum([1, 2, 3, 4, 5]) # 15
# # Об’єднує рядки зі списку:
# reduce(f, ["cat", "dog", "hedgehog", "gecko"]) # 'catdoghedgehoggecko'
# # Це саме те, що робить str.join():
# "".join(["cat", "dog", "hedgehog", "gecko"]) # 'catdoghedgehoggecko'

from functools import reduce

# print(reduce(lambda x, y: x + y, data))
# Факториал натурального числа n можна реалізувати за допомогою reduce() і range():
def multiply(x, y):
  return x * y

def factorial(n):
  from functools import reduce
  return reduce(multiply, range(1, n + 1))

def factorial(n):
  from functools import reduce
  return reduce(lambda x, y: x * y, range(1, n + 1))
# factorial(4) # 24
# factorial(6) # 720

def factorial(n):
    return reduce(lambda x, y: x * y, range(1, n +1))

# print(factorial(4))

# print(factorial(6))

# максимальне значення в списку.
# Для цього в Python передбачено вбудовану функцію max(),
# max([23, 49, 6, 32]) # 49

# також можете використовувати reduce():
def greater(x, y):
  return x if x > y else y

# reduce(greater, [23, 49, 6, 32]) # 49


# Якщо ви вказуєте початкове значення, тоді reduce() запускає перше часткове обчислення,
# використовуючи початковий і перший елемент iterable.
def f(x, y):
  return x + y

# Reduce function with <init> argument
# reduce(f, [1, 2, 3, 4, 5], 100)  # (100 + 1 + 2 + 3 + 4 + 5) # 115

# Using lambda:
# reduce(lambda x, y: x + y, [1, 2, 3, 4, 5], 100) # 115

# You could readily achieve the same result without reduce():
# 100 + sum([1, 2, 3, 4, 5]) # 115

# reduce() об’єднує елементи для створення єдиного результату. цей результат може бути складеним об’єктом, таким як список або кортеж. ви можете реалізувати map() у термінах reduce():
# numbers = [1, 2, 3, 4, 5]
# list(map(str, numbers)) # ['1', '2', '3', '4', '5']

# def custom_map(function, iterable):
#   from functools import reduce
#   return reduce(
#       lambda items, value: items + [function(value)],
#       iterable,
#       [],
#   )
# list(custom_map(str, numbers)) # ['1', '2', '3', '4', '5']
# # You can implement filter() using reduce() as well:
# numbers = list(range(10))
# def is_even(x):
#   return x % 2 == 0
# list(filter(is_even, numbers)) # [0, 2, 4, 6, 8]
# def custom_filter(function, iterable):
#   from functools import reduce
#   return reduce(
#       lambda items, value: items + [value] if function(value) else items,
#       iterable,
#       []
#   )
# list(custom_filter(is_even, numbers)) # [0, 2, 4, 6, 8]

# # Сума парних чисел: filter() і reduce()
# numbers = [1, 3, 10, 45, 6, 50]
# def is_even(number):
#   return number % 2 == 0

# # reduce() обчислює суму всіх парних чисел, які надає filter().
# even_numbers = list(filter(is_even, numbers))

# # reduce() використовує лямбда-функцію
# reduce(lambda a, b: a + b, even_numbers) # 66

# # як з’єднати filter() і reduce(), щоб отримати той самий результат
# reduce(lambda a, b: a + b, filter(is_even, numbers)) # 66
