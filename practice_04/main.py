# # # 1 задание
x = 27
def show():
    x = 17
    print(x)
show()
print(x)

# Вывод программы 
# 17
# 27

# ынутри функции show() используется локальная переменная x со значением 17. В основновном коде испольльзуется глобальная перменная x со знавчением 27. Присвание x = 17 внутри функции создает новуб локальную переменную, при это не изменяет внешний x




# 2 задание args
def total (*args):
    return sum(args)

print(total(17, 18,19))




# 3 задание kwargs
def person(**kwargs):
    name = kwargs.get("name", "Гость")
    age = kwargs.get("age", 0)
    return name, age

print(person(name = "Максим", age = 18))




# 4 задание
def increase(x):
    return x + 2

def apply(func, value):
    return func(value)

print(apply(increase, 2))




# 5 задание
def countdown(n):
    if n == 0:
        return
    print(n)
    countdown(n-1)

countdown(2)