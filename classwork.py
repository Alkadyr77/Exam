# 1. Напишите функцию stats(lst), которая принимает список чисел и возвращает словарь с минимумом, максимумом, средним и суммой.
def stats(ls: list):
    print(f'min: {min(ls)}')
    print(f'max: {max(ls)}')
    print(f'avg: {sum(ls)/len(ls)}')
    print(f'sum: {sum(ls)}')

ls=list(map(int, input('Введите числа через пробел: ').split(' ')))
stats(ls)
stats([2,3, 4, 5])

# 2. Напишите функцию count_words(text), которая принимает строку и возвращает словарь, где ключ — слово (в нижнем регистре), значение — сколько раз оно встречается. Знаки препинания убрать.
def count_words(text: str):
    dict1 = {}

    words = text.split()

    for word in words:
        word = word.lower()
        
        if word in dict1:
            dict1[word] += 1
        else:
            dict1[word] = 1

    print(dict1)

        
count_words("Привет мир привет Python мир мир")

#3. Напишите программу-калькулятор. Пользователь вводит два числа и операцию (+, -, *, /). Программа выводит результат. При делении на ноль — сообщение об ошибке.
try:
    num1 = int(input('Введите первое число: '))
    num2 = int(input('Введите второе число: '))
    oper = input('Операция (+, -, *, /): ')
    if oper == '+':
        result=num1+num2
    elif oper == '-':
        result=num1-num2
    elif oper == '*':
        result=num1*num2
    elif oper == '/':
        result=num1/num2
    else:
        print('неизвестная операции')
    print(f'Результат: {num1} {oper} {num2} = {result}')
except ZeroDivisionError:
    print('Ошибка: деление на ноль')

#4. Напишите функцию season(month), которая принимает номер месяца (1–12) и возвращает название сезона. При неверном вводе вернуть "Неверный месяц".
def season(month: int):
    if month==1 or month==2 or month==12:
        print('Зима')
    elif month==4 or month==5 or month==3:
        print('Весна')
    elif month==6 or month==7 or month==8:
        print('Лето')
    elif month==9 or month==10 or month==11:
        print('осень')
    else:
        print('неверный месяц')
season(12)

#5. Напишите функцию safe_input(prompt, type_func), которая запрашивает ввод у пользователя и пытается преобразовать к нужному типу. Если не получается — просит ввести заново (максимум 3 попытки). Возвращает значение или None.
def safe_input(prompt, type_func):
    n=0
    while n<3:
        try:
            num=type_func(input(prompt))
            return num
        except Exception:
            print('Ошибка! Попробуйте ещё раз.')
            n+=1

    return None
age= safe_input("Введите возраст: ", int)
print(age)

#6. Напишите функцию parse_numbers(text), которая принимает строку с числами через запятую и возвращает список чисел. Нечисловые значения пропускаются, но добавляются в список ошибок. Функция возвращает кортеж (numbers, errors).
def parse_numbers(text: str):
    text=text.split(',')
    numbers=[]
    errors=[]
    for word in text:
        try:
            if float(word):
                    numbers.append(word)
        except Exception:
            errors.append(word)
    print(f"{numbers}, {errors}")
parse_numbers("1, 2, abc, 3.5, , xyz, 10")

#7. Напишите функцию generate_password(length=8, use_digits=True, use_special=False), которая генерирует случайный пароль.
def generate_password(length: int, use_digits=bool, use_special=bool ):
    import random
    for i in range(length):
        if use_digits==True:
            word=random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789')
            print(word, end='')
        elif use_digits==False:
            word=random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
            print(word, end="")
        elif use_special==True:
            word=random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%&*!^')
            print(word, end="")

    print('')
generate_password(12, use_digits=True)

#8. Напишите функцию apply_to_each(lst, func), которая применяет функцию func к каждому элементу списка и возвращает новый список. Затем используйте её с разными функциями.
def apply_to_each(lst: list, func):
    result = []
    
    for element in lst:
        result.append(func(element))
    
    return result
print(apply_to_each([1, 2, 3], lambda x: x*2))

#9.  Сумма вложенного списка. Напишите рекурсивную функцию nested_sum(lst), которая считает сумму всех чисел во вложенном списке любой глубины.
def nested_sum(lst: list):
    counter=0
    for x in lst:
        if isinstance(x, list):
            counter+=nested_sum(x)
        else:
            counter+=x 
    return counter
        
print(nested_sum([1, 2, [3, 4], [5, [6, 7]]]))

#10. 


#11. Напишите декоратор @timer, который измеряет и печатает время выполнения функции.
import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()       
        result = func(*args, **kwargs)  
        end = time.time()            
        print(f"Время выполнения: {end - start}")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)
    return "done"
print(slow_function())

#13. Напишите функцию make_counter(start=0), которая возвращает функцию-счётчик. Каждый вызов счётчика возвращает следующее значение. Используйте замыкание и nonlocal.

def make_counter(start=0):
    count = start
    
    def counter():
        nonlocal count
        count += 1
        return count
    
    return counter
print(make_counter(10))