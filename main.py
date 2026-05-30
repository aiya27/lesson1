# переменные


# x=30
# a=20
# print(x)

# ---------
# мат.операторы

# print(24+12)
# num1=21
# num2=24

# result=num1+num2
# result1=num1-num2
# result2=num1*num2
# result3=num1/num2
# print(result)
# print(result1)
# print(result2)
# print(result3)

# ----------

# x=5
# x=18
# print(x)

# ------------
# countProducts=100
# countProducts=200
# print(countProducts)

# -------------
# список(list)
# x=[5,100,200,123,9,12]
# print(x[3]+x[5])

# ---------------

# names=['Adam', 'Bob', 'Sam', 'Robert']
# print(names[2])

# ----------------

# print("hello " + "guys")

# ----------------

# names=['Adam', 'Bob', 'Sam', 'Robert']
# print('hello ' + names [3] + '. Welcome '+ names[1] + ". Hi " + names[2])

# ---------------

# just=['Adam', 12, "Robert", 100, 13, 78, "Astana"]
# print(just)

# -----------------
# firstName=input('Как тебя зовут: ')
# print('Привет ' + firstName)

# ------------------

# age=int(input('Сколько тебе лет: '))
# res=2026-age
# print("Ты", res, "года")

# HomeWork----------

# firstName=input('What is your name?')
# print('Hi Dear ' + firstName)
# ageNum=input('How old are you?')
# print('oh wow ' + ageNum + ' is a huge number!')
# quest1=input("Where do you live?")
# print("Nice, "+quest1+"I know where it is! What is your favorite color?")

# theList=['Usa','Canada','Puerto Rico','Kazakhstan','Europe']
# print(theList[3] + ' is the best country in the world.')
# theList2=[276,7629,7654,987663]
# print(theList2[1])
# age2=int(input('How old are you?'))
# result2=100-age2
# print('So if we minus your age out of 100, it will be =', result2)

# ---------------

# print(5+"Hello") ошибка + нельзя, нужна запятая 
# print(5, "Hello")
# print(int('5')+5) без int число читать не будет

# ---------------


# метод списка append (добавлять в список)
# x=[12, 43, 40]
# x.append(70)
# print(x)


#  ---------------


# users=[]
# print(users)
# firstname=input('как тебя зовут?: ')
# users.append(firstname)
# print(users)


# ---------------


# условие, if
# x=10
# if x>5:
#     print('Hello')


# ----------------


# x=10
# if x>5:
#     print('hello')
# else:
#     print('guys')


# ---------------


# age=int(input('введите возраст: '))
# if age>17:
#     print('вы успешно зарегались')
# else:
#     print('извините')


# --------------


# == это означает равно (2 равно)
# = это знак присвоения


# password='astana2026'
# getPass=input('введите пароль: ')
# if getPass == password:
#     print('Welcome admin')
# else:
#     print('incorrect')

# --------------



# hello=10
# print(type(hello))
# hello='Astana'
# print(type(hello))



# --------------


# tel=input('введие номер: ')
# if type(tel)=='str':
#     print('неверные данные')
# else:
#     print('мы вас сохранили')


# --------------



# result="hello"
# if(10>5):
#     result='bolwe'
# else:
#     result="menwe"
# print(result)



# --------------


# name="John"
# firstname=input("whats your name: ")
# if firstname==name:
#     print("welcome admin")
# else:
#     print('incorrect')


# ---------------



# homework attend + if 
# поработать со списком что то добавить через attend автоматом

# theList=[1,2,3, "Moscow", "Arsenal", "Hobby"]
# theList.append(123)
# print(theList)

# theNumber=55
# if theNumber>45:
#     print("right")
# else:
#     print("wrong")

# theWord='Good'
# num1=5
# num2=10
# if(num2>num1):
#     theWord=('Right')
# else:
#     theWord=('notRight')
# print(theWord)


# --------------
# elif 

# season=input('сезон г.р: ')
# if season == 'зима':
#     print('холодно')
# elif season == 'весна':
#     print('прикольно')
# elif season == 'лето':
#     print('жарко')
# elif season == 'осень':
#     print('красиво')
# else:
#     print('не корректный сезон')


# -------------

# множественный оператор and, or, not (вспомогательные (или или или несколько данных в одну if))

# спросить у пользователя месяц рождения и вывести сезон рождения

# month=input('в каком месяце ты родился? ')
# if month=='12':
#     print('winter')
# if month=='1':
#     print('winter')
# if month=='2':
#     print('winter')
# if month=='3':
#     print('spring')
# if month=='4':
#     print('spring')
# if month=='5':
#     print('spring')
# etc

# --------------
# or как используется

# month=input('в каком месяце ты родился? ')

# if month== '12' or month=='1' or month=='2':
#     print ('winter')
# elif month=='3' or month== '4' or month=='5':
#     print ('spring')
# elif month=='6' or month=='7' or month== '8':
#     print('summer')
# elif month=='9' or month=='10' or month=='11':
#     print('autumn')
# else:
#     print('no month')

# -------------


# AND как используется 


# correctLogin='root'
# correctpass='admin123'
# login= input('Login: ')
# password=input('password: ')
# if login==correctLogin and password==correctpass: 
#     print("welcome")
# else:
#     print("incorrect login and password")

# --------------



# login='key'
# password='qwerty123'
# login1=input('login: ')
# password1=input('password: ')
# age1=int(input('age: '))
# if login==login1 and password == password1 and age1>=18:
#     print('right')
# else:
#     print('wrong')


# homework ---------

# регистрация - спросить у пользователя имя фамилия возвраст логин пароль еще раз пароль (againPassword)

# все данные сохраняем в список (registerData) только в том случае если ему 18 и пароли должны совпасть 




# registerData=[123]

# name='Andrey'
# name1=input('name: ')

# lastName='Ivanov'
# lastname1=input('lastname: ')

# login='morning'
# login1=input('login: ')

# pass0='night'
# pass01=input('password: ')

# pass00='night'
# pass002=input('confirm the password: ')

# age=int(input('age: '))

# registerData.append(name1)
# registerData.append(lastname1)
# registerData.append(login1)
# registerData.append(age)

# if name==name1 and lastName==lastname1 and login==login1 and pass0==pass01 and pass00==pass002 and age>=18:
#     print('WELCOME')
#     print(registerData)
# else:
#     print('NO WAY')

# ------------

# theNameList=['Amina', 'Salta', 'Daniyar']
# theLastNameList=['Bekova', 'Amirhanov', 'Nurman']
# theAgeList=[24,19,48]

# pName=input('Your Name: ')

# pLastName=input('Your Last Name: ')

# Age=int(input("Your age: "))

# pLogin=input('Login: ')

# pPassword=input('Password: ')

# pPasswordCheck=input('Password again: ')


# if Age>=18 and pPassword==pPasswordCheck:
#     print('You have been sucessfully added to our list!')
#     theNameList.append(pName)
#     theLastNameList.append(pLastName)
#     theAgeList.append(Age)
# else:
#     print('I am sorry but please contact our manager!')

# print(theNameList)
# print(theLastNameList)
# print(theAgeList)

# ----------
# integer (int) - любое целостное число без остатков

# x=10
# print(type(x))

# -----------
# float - число с остатком

# x=10.5
# print(type(x))

# ----------
# string (str) - строка текст буква предложение

# y='hello'
# print(type(y))

# -----------

# boolean - логика (True, False)

# x=True
# print(type(x))

# -----------
# преобразование типов

# x=10
# x=float(x)
# print(type(x))
# print(x)

# ----------

# x='20'
# x=int(x)
# print(x*2)

# ----------

# x=10
# x=bool(x)
# print(x)
 
# ------------

# ЦИКЛЫ (for _ in , while, do while) - повторяющие действия

# цикл while 

# i=0
# while i<3:
#     print('astana')
#     i=i+1

# -------------

# цикл for
  
# for i in range(3):
#     print('almaty')


# --------------

# users=['айдос', 'Болат', 'Айгуль', 'бахыт', "Дана"]

# print("Здравствуйте " + users [0] + ". Вы получили бонус в размере 500")
# print("Здравствуйте " + users [1] + ". Вы получили бонус в размере 500")
# print("Здравствуйте " + users [2] + ". Вы получили бонус в размере 500")

# ----------------

# users=['айдос', 'Болат', 'Айгуль', 'бахыт', "Дана", 'bekbolat', 'ivan']


# for i in users:
#      print('Здравствуйте ' + i + '. Вы получили бонус в размере 500')

# ----------------

# Все по 500 но
# Айдын и Аскар получают по 700 бонусов


# users=['Gulzhan', 'Marzhan', 'Zhol991', 'Aidyn']
# users2=['Anita', 'Askar']

# for i in users:
#       print('Здравствуйте ' + i + '. Вы получили бонус в размере 500')

# for i in users2:
#      print('Здравствуйте ' + i + '. Вы получили бонус в размере 700')


# ------------------

# users=['айдос', 'Болат', 'Айгуль','AIDYN','бахыт', "Дана", 'bekbolat', 'ASKAR', 'ivan']

# for user in users:
#     if user=='AIDYN' or user=='ASKAR':
#         print('Здравствуйте ' + user + '. Вы получили бонус в размере 700')
#     else:
#         print('Здравствуйте ' + user + '. Вы получили бонус в размере 500')


# -----------------

# users=['айдос', 'Болат', 'Айгуль','AIDYN','бахыт', "Дана", 'bekbolat', 'ASKAR', 'ivan']
# bonusPoint=0
# for user in users:
#     if user=='AIDYN' or user=='ASKAR':
#         bonusPoint=700
#     else:
#         bonusPoint=500
#     print('Здравствуйте ' + user + '. Вы получили бонус в размере'+str(bonusPoint))

# ------------------
# x=0
# for i in range(3):
#     num=int(input('введите число: '))
#     x=x+num
# print(x)

# -------------------

# sum=0
# for i in range(3):
#     num=int(input("Введите число: "))
#     if num>10:
#         sum=sum+num
# result=sum/2
# print(int(result))

# -------------------

# Модули

# import random
# x=random.randint(1, 10)
# print(x)


# ------------------

# import random 
# users=['айдос', 'Болат', 'Айгуль','AIDYN','бахыт', "Дана", 'bekbolat', 'ASKAR', 'ivan']
# x=random.randint(0, 8)
# print(users[x])


# ------------------
# Homework

# import random

# list=['Bonus + 500', 'Travel Ticket', 'Book', 'Movie for 2']

# Name=input('Your Name: ')

# LastName=input('Your Last Name: ')

# Age=int(input("Your age: "))

# if Age>=18:
#     number=int(input('Введите число: '))
# else:
#     print('нельзя')     
    
# # (как показать чтобы после команды нельзя программа закрывалась)

 
# num=random.randint(1, 5)
# result=num+number


# if int(result)>9:
#     number1=int(input('Введите другое число: '))

# # (как показать что после второй неудачной введеной цифры команда либо закрывалась либо писала что то типа нет)

# else:
#     print("подарок")
#     x=random.randint(0,3)
#     print(list[x])


# -----------------------
# функция def (работает как черновик потом чтобы не смешивалось между заданиями по раздельности каждая работала)
# (все чтто внутри функц def является локальным)
# def checkType():
#     age=int(input('введите возраст: '))
#     if age>17:
#         print('вы успешно зарегались')      
#     else:
#         print('извините')


# checkType()


# def checkSeason():
#     month=input('в каком месяце ты родился? ')
#     if month=='12':
#         print('winter')
#     if month=='1':
#         print('winter')
#     if month=='2':
#         print('winter')
#     if month=='3':
#         print('spring')
#     if month=='4':
#         print('spring')
#     if month=='5':
#         print('spring')

# checkSeason()


# ------------------------


# name = None 


# def hi():
#     name=input('Name: ')
#     print('hello' + name)


# def next():
#     hi()
#     print('hello' + name)

# ----------------------

# next()

# def just():
#     x=10

# def guys():
#     print(x)

# guys()


# ----------------------
# функция global 


# name='Aidos'

# def hi():
#     global name
#     name='John'
#     print(name)

# def next():
#     print(name)


# hi()
# next()


# -----------------------
# функция plus и minus (прибавляет на 1 или минусует)

# plus()
# plus()
# plus()
# plus()
# minus()
# minus()

# ------------------------
# num=0
# def plus():
#     global num
#     num=num+1
#     print(num)

# plus()
# plus()
# plus()

# Добавить функцию minus() которая уменшает значение на 1. Но меньше 0 быть не может. 
# Функция plus() максимум может дойти до 10 и быть больше не может


# ----------------------
# Homework

# num=10
# def minus():
#     global num
#     num=num-1
#     if num>-1:
#         print(num)
    

# minus()
# minus()
# minus()
# minus()
# minus()
# minus()
# minus()
# minus()
# minus()
# minus()
# minus()

# num=0

# def plus():
#     global num
#     num=num+1
#     if num<11:
#         print (num)

# plus()
# plus()
# plus()
# plus()
# plus()
# plus()
# plus()
# plus()
# plus()
# plus()
# plus()
# plus()
# plus()
# plus()
# plus()
# plus()
# plus()

# ----------------------
# функции plus() и minus()

# num=0

# def plus():
#     global num
#     num=num+1
#     print(num)


# def minus():
#     global num
#     num=num-1
#     print(num)

# plus()
# plus()

# ------------------------
# def hello():
#     print('Welcome guys')

# hello()

# -------------------------

# def hello():
#     return "Hello guys"


# print(hello())

# --------------------------

# def getName():
#     username=input('Name: ')
#     if username=="John":
#         print('Welcome admin')
#     else:
#         print('You are not admin')

# hello()
# ---------------------------
# userName=""

# def getName():
#     global userName
#     userName=input('Name: ')

# def checkName():
#     global userName
#     if userName=='John'
#     print("Welcome admin")
# else:
#     print('You are not admin')

# getName()
# checkName()

# ---------------------------

# def getName():
#     userName=input('Name: ')
#     return userName

# def checkName():
#     userName=getName()
#     if userName()=='John':
#         return("welcome admin")
#     else:
#         return('YOU ARE NOT ADMIN')


# def showMsg():
#     result=checkName()
#     print(result)


# showMsg()


# ---------------------------
# Есть функция hello(). Спрашиваем у пользователя 3 числа. 
# Есть функция hi(). Умножаем эти числа на 2
# Есть функция just(). Проверяем эти числа больше чем 20. Те которые больше 20 делим на 2
# Есть функция again(). Выводим все эти числа в консоли



# def hello():
#     num=int(input("Выберите число: "))
#     num1=int(input("Выберите число: "))
#     num2=int(input("Выберите число: "))
#     theList=[num, num1, num2]
#     return theList 

# def hi():
#     theList=hello()
#     num1=int(theList[0]*2)
#     num2=int(theList[1]*2)
#     num3=int(theList[2]*2)
#     newList=[num1, num2, num3]
#     return newList


# def just():
#     newList=hi()
#     if newList[0]>20:
#         result1=newList[0]/2
#     if newList[1]>20:
#         result2=newList[1]/2
#     if newList[2]>20:
#         result3=newList[2]/2
#     done=[result1, result2, result3]
#     return done

# def again():
#     done=just()
#     print(done)

# again()
    


# -------------------------

# def hello1():
#     name="John"
#     print("Hello " + name)

# def hello2():
#     name="Sam"
#     print("Hello " + name)

# def hello3():
#     name="Tom"
#     print("Hello " + name)


# -------------------------
# Параметры

# def hello(name):
#     print("Hello " + name)

# hello('John')
# hello("Tom")
# hello("Sam")

# -------------------------

# def plus1():
#     countUsers=100
#     countProducts=70
#     print(countUsers+countProducts)
# def plus2():
#     averageSum=200
#     countProducts=70
#     print(averageSum+countProducts)
# def plus3():
#     sumPoints=167
#     sumLevel=20
#     print(sumPoints+sumLevel)

# plus1()
# plus2()
# plus3()

# -------------------------

# countUsers=100
# countProducts=70

# def plus(a,b):
#     print(a+b)

# plus(200,100)
# plus(countUsers,countProducts)

# -------------------------


# plus(10,32,'*')-> вместо умножения могут быть + , - , /.

# def plus(a,b,c):
#     if c=="*":
#         print(a*b)
#     elif c=="/":
#         print(a/b)
#     elif c=="+":
#         print(a+b)
#     elif c=="-":
#         print(a-b)

# plus(130,5,"-")
# plus(68,2,"/")
# plus(10,2,"*")

# ---------------------------

# just (12,30) если 12 больше чем 30 то вывести 12 умноженное на 10

# def just(a,b):
#     if a>b:
#         print(a*10)
# just(120,30)


# ---------------------------

# addNum([12, 23, 45, 54, 3], 30) Добавить 30 в конец списка 
# checkNum([12, 23, 45, 54, 3], 30) Если 30 нет в списке добавить, если есть вывести "30 уже есть в списке"
# -----------------------------



# def addNum(a,b):
#     a.append(b)
#     print(a)

# addNum([12,25,45],30)



# def checkNum(a,b):
#     for i in a:
#         if i==b:
#             print("Already have")
#         else:
#             a.append(b)    
#             print(a)

# checkNum([10,20,25],30)
         

# ---------------------------
# флажок - линейный поиск (из списка)

# nums=[12,32,43,23,54,98,32]
# x=0
# for i in nums:
#     if i==54:
#         x=1
        
# if x==1:
#     print('found')
# else:
#     print('Not found')


# ----------------------------
# динамичные данные - переменные с прикрепленными переменными

# name='John'
# age=20
# city="Astana"
# work='IT'
# hobby='movie'
# # соединение динамики и статики
# print('Привет я ' + name + '. Город ' + city + '. Мне ' + str(age) + ' лет. Я работаю в сфере ' + work)
# # форматированный вывод
# print(f'Привет я {name}. Город {city}. Мне {age} лет. Я работаю в сфере {work}')

# или

# result=f'Привет я {name}. Город {city}. Мне {age} лет. Я работаю в сфере {work}'

# print(result)

# -----------------------------
# значения в списке можно менять

# x=[12,32,56]

# print(x)

# x[0]=13

# print(x)


# ------------------------------
# кортеж (tuple) - идея tuple безопасный список (нельзя внести изменения)

# x=[12,32,56] 
# # x - обычный список 
# y=(12,32,56) 
# # y - tuple

# # print(x)
# # print(y)
# print(y[0])

# y[0]=13 вот так нельзя менять в tuple (вообще нельзя менять)


# ------------------------------

# set - множества - не хранит в себе дубликатов
# w={} - set - не соблюдает порядок но не допускает повторений

# x=[12,32,56,32]
# y=(12,32,56,32)
# w={12,32,56,32}
 
# print(x)
# print(y)
# print(w)

# также, удаляет ненужные элементы но это уже не список, поэтому нужно будет сделать обратно список 

# x=[23,32,34,12,34,45,43,233,54,55,54,23,21]

# y=set(x)

# w=list(y)
  
# или

# w=tuple(y)

# print(w)

# ----------------------------
# Д/З
# hello([12,212,323,12,21323], 'tuple') -> вместо слов tuple может быть set какое слово выбрано тем и будет список

# def hello(a,b):
#     if b=='tuple':
#         c=tuple(a)
#     elif b=='set':
#         c=set(a)
#     print(c)


# hello([12,212,323,12,21323], 'set')
# --------------------------------
# Д/З
# hello(['john@mail.ru', 'sam@gmail.com', 'adam@gmail.com', 'tom@gmail.com']) -> Спрашивае у пользователя почту. Добавляем в список без разницы есть он в списке или нет. Выводим почты но без дубликатов


# def hello(a):
#     b=input('Email please: ')
#     a.append(b)
#     c=set(a)
#     w=list(c)
#     print(w)

# hello(['john@mail.ru', 'sam@gmail.com', 'adam@gmail.com', 'tom@gmail.com', 'john@mail.ru', 'sam@gmail.com'])

# -------------------------------
# словарь(dictionary(dict)) - описывает каждый элемент в списке (дает больше инфы), а обычный лист просто хранит инфу по порядку

# x=12
# y=[23,32,1212,3223]
# w=(12,32,44,2)
# u={12,32,11,23}
# users=['Aidos', 'John', 'Sam', 'Bob']

# функция словаря (при цифрах не обязательно ставить ковычки):

# user={
#     'firstName': 'John',
#     'lastName': 'Doe',
#     'age': 30,
#     'city': 'Astana',
#     'email': 'John_doe@gmail.com'
# }
    
# print(f'Привет {user['firstName']}')


# ---------------------------------

# from itertools import product


# product1={
#     'name': 'Laptop',
#     'model': 'Asus',
#     'ram':32,
#     'proc': 'Intel Core I7',
#     'price': 12343,
#     'gpu': 'RTX 4050',
#     'colors': ['red', 'gray', 'blue', 'green']
# }

# # Если идет перечисление инфы как в примере "colors", всегда и везде используется список = перечисление = список

# product2={
#     'name': 'Laptop',
#     'model': 'HP',
#     'ram': 64,
#     'proc': 'Intel Core I9',
#     'price': 999999,
#     'gpu': 'RTX5090',
#     'colors': ['red', 'gray', 'blue', 'green']
# }

# product3={
#     'name': 'Laptop',
#     'model': 'Lenovo',
#     'ram': 16,
#     'proc': 'Intel Core I5',
#     'price': 999999,
#     'gpu': None,
#     'colors': ['red', 'gray', 'blue', 'green']
# }
# # Если у какого то товара нету определенной инфы, а у других есть то лучше указать одно из вышепредставленных вариантов (e.x: 'gpu': None / 'null' / False)

# products=[product1, product2, product3]

# # можно перезаписать инфу:

# products[0]['price']=5555

# # Как вытащить определенную инфу из списка:

# print(products[2]['gpu'])

# # Как вытащить определенную инфу из листа в списке:

# print(products[1]['colors'][1])


# ----------------------------
# Д/З
# спрашиваем у пользователя модель. если есть выводим ценник данного моделя. если нет то 'такого товара нет'

# product1={
#     'name': 'Laptop',
#     'model': 'Asus',
#     'ram':32,
#     'proc': 'Intel Core I7',
#     'price': 70.000,
#     'gpu': 'RTX 4050',
#     'colors': ['orange', 'white', 'dark blue', 'tiffany']
# }

# product2={
#     'name': 'Laptop',
#     'model': 'HP',
#     'ram': 64,
#     'proc': 'Intel Core I9',
#     'price': 150.000,
#     'gpu': 'RTX5090',
#     'colors': ['pink', 'purple', 'blue', 'green']
# }

# product3={
#     'name': 'Laptop',
#     'model': 'Lenovo',
#     'ram': 16,
#     'proc': 'Intel Core I5',
#     'price': 300.000,
#     'gpu': None,
#     'colors': ['red', 'gray', 'black', 'yellow']
# }

# products=[product1, product2, product3]

# def searchLaptop():
#     userModel=input('What model? ')

#     found=False
#     foundLaptop=False

#     for i in products:
#         if userModel==i['model']:
#             foundLaptop=i
#             found=True
            
#     if found:
#         print(f'{foundLaptop['price']}.тг')
#     else:
#         print('Not found')

# searchLaptop()


# -------------------------------------
# Д/З

# 1) Спрашиваем у поль.з сумму. Выводм только те которые цена меньше чем данная сумма. 


# product1={
#     'name': 'Laptop',
#     'model': 'Asus',
#     'ram':32,
#     'proc': 'Intel Core I7',
#     'price': 70.000,
#     'gpu': 'RTX 4050',
#     'colors': ['orange', 'white', 'dark blue', 'tiffany']
# }

# product2={
#     'name': 'Laptop',
#     'model': 'HP',
#     'ram': 64,
#     'proc': 'Intel Core I9',
#     'price': 150.000,
#     'gpu': 'RTX5090',
#     'colors': ['pink', 'purple', 'blue', 'green']
# }

# product3={
#     'name': 'Laptop',
#     'model': 'Lenovo',
#     'ram': 16,
#     'proc': 'Intel Core I5',
#     'price': 300.000,
#     'gpu': None,
#     'colors': ['red', 'gray', 'black', 'yellow']
# }

# products=[product1, product2, product3]


# summa= int(input("Price?: "))
# foundLaptops=[]

# for product in products:
#     if summa > product['price']:
#         foundLaptops.append(product)

# if len(foundLaptops)>0:
#     print(foundLaptops)
# else:
#     print('no')


# 2) Спрашиваем у поль.з модель. Если есть спрашваем цвет. Если цвета нет. То выводим товара нет. Если цвет есть выводим цену и даем 30% скидки


# mod=input('What Model? ')

# for product in products:
#     if mod.lower().strip()==product['model'].lower():
#         color=input('color? ')
#         if color in product['colors']:
#             summa=int(product['price']+(product['price']*30)/100)
#             print(summa)
#         else:
#             print('no')


# ------------------------------


# lower().strip() - T9 для пользователя исправление ошибок в виде пробелов и больших букв, нужно вставлять в предполагаемое окно ответа пользователя и upper() наоборот  

# print('hello'.lower())
# print('hello'.upper())


# product1={
#     'name': 'Laptop',
#     'model': 'Asus',
#     'ram':32,
#     'proc': 'Intel Core I7',
#     'price': 70.000,
#     'gpu': 'RTX 4050',
#     'colors': ['orange', 'white', 'dark blue', 'tiffany']
# }

# product2={
#     'name': 'Laptop',
#     'model': 'HP',
#     'ram': 64,
#     'proc': 'Intel Core I9',
#     'price': 150.000,
#     'gpu': 'RTX5090',
#     'colors': ['pink', 'purple', 'blue', 'green']
# }

# product3={
#     'name': 'Laptop',
#     'model': 'Lenovo',
#     'ram': 16,
#     'proc': 'Intel Core I5',
#     'price': 300.000,
#     'gpu': None,
#     'colors': ['red', 'gray', 'black', 'yellow']
# }

# products=[product1, product2, product3]

# mod=input('What Model? ')

# for product in products:
#     if mod.lower().strip()==product['model'].lower():
#         color=input('color? ')
#         if color in product['colors']:
#             summa=int(product['price']+(product['price']*30)/100)
#             print(summa)
#         else:
#             print('no')


# ------------------------------
# try, except
 
# def hello():
#     try:
#         x=int(input('number: '))
#         res=x/2
#         return res
#     except ValueError:
#         return 'not number'

# print(hello())

# справшиваем число 2 раза потом 1 число делим на 2 и выводим результат

# def hello():
#     try:
#         x=int(input('number: '))
#         y=int(input('number: '))
#         res=x/y
#         return res
    
#     # except ValueError:
#     #     return 'thats not a number'
#     # except ZeroDivisionError:
#     #     return 'cant divide by 0'

#     except:
#         return 'error'

# print(hello())

# ------------------------------

# ООП - обьектно ориентированное программирования
# стиль или вид программирования
# алтернатива его это функциональное программирование (то что мы делали функции по очереди каждую, где каждая является def) но инус ФП это нету связи нету понимания кто откуда и после чего ( вразброс) => нужна функция входа выхода и внутренней части


# def run():
#     print('ya begu')

# def attack(enemy):
#     enemy['hp']=enemy['hp']-character2['damage']
        # print(enemy['hp'])

# character1={
#     'name': 'John',
#     'hp':100,
#     'sila': 10,
#     'lovkost':12,
#     'damage':20,
#     'bronya': 5, 
#     'fraza': 'Hello guys',
#     'run': run,
#     'attack': attack
# }

# character2={
#     'name': 'Sam',
#     'hp':120,
#     'sila':40,
#     'damage':10,
#     'lovkost':5,
#     'bronya': 10,
#     'fraza': 'Welcome guys',
#     'run': run,
#     'attack': attack
# }

# character3={
#    'name': 'Tom',
#    'hp':90,
#    'sila': 7,
#    'lovkost':20,
#    'damage':7,
#    'bronya': 4,
#    'fraza': 'Just text',
#    'run': run,
#     'attack': attack
# }
 

# character2['attack'](character3)


# ------------------------------
# Шаблон 1(ООП)
# Класс и конструкция

# class Character:
#     def __init__(self, name, hp, damage, fraza):
#         self.name=name
#         self.hp=hp
#         self.damage=damage
#         self.fraza=fraza

# # по шаблону создаем героя

# Character1= Character('John', 100, 20, 'Hello guys')

# # Как попросить показать конкретную инфу конкретного героя

# print(Character1.name)

# Character2= Character('Tom', 80, 30, 'Just Text')
# Character3= Character('Robert', 120, 10, 'Welcome guys')

# print(Character2.name)
# print(Character3.name)



# pass - означает пусто, пока пусто (чтобы ошибка не выходила)

# def hello():
#      pass 

# ------------------------------
# Метод - (def showInfo(self)) - свой def внутри функции def

# class Character:
#     def __init__(self, name, team, live, hp, damage, armor, fraza):
#         self.name=name
#         self.team=team
#         self.live=live
#         self.hp=hp
#         self.damage=damage
#         self.armor=armor
#         self.fraza=fraza


#     def showInfo(self):
#         return f'Я {self.name}. Моя команда {self.team}. Мой статус {self.live}. Мой ХП {self.hp}. Мой урон {self.damage}. Моя броня {self.armor}. Победная фраза {self.fraza}'
    
#     def attack(self, enemy):
#         if self.team==enemy.team:
#             print('Это союзник')
#             return
        
#         if enemy.hp<=0:
#             enemy.live=False
#             enemy.hp=0
#             print (f'{enemy.name} умер')
#             return

#         if self.live==False:
#             print("Он мертв")
#             return
        
#         realDamage=self.damage*(100-enemy.armor)/100
#         enemy.hp = enemy.hp - realDamage
#         print(f'{self.name} атакует {enemy.name}. Нанес урон {self.damage}. У {enemy.name} осталось ХП:{int(enemy.hp)}')

        
# Character1= Character('John', 'A', True, 100, 20, 5, 'Hello guys')
# Character2= Character('Tom', 'B', True, 80, 60,  15, 'Just Text')
# Character3= Character('Robert', 'A', True, 120, 10, 10, 'Welcome guys')
# Character4= Character('Adam', 'B', True, 130, 8, 20, 'For Example')

# # Вызываем метод

# # print(Character1.showInfo())
# # print(Character3.showInfo())


# Character2.attack(Character3)
# Character2.attack(Character3)
# Character2.attack(Character3)
# Character2.attack(Character3)
# Character2.attack(Character3)
# Character2.attack(Character3)
# Character2.attack(Character3)


# ------------------------------
# Наследование =классы и подклассы

# class Animal:
#     def __init__(self, name, age, weight, brade, gender, color, sound):
#         self.name=name
#         self.age=age
#         self.weight=weight
#         self.brade=brade
#         self.gender=gender
#         self.color=color
#         self.sound=sound
#     def showInfo(self):
#         return f' Я {self.name}. Возраст: {self.age}'
#     def saySound(self):
#         return f'{self.name} издаю извук {self.sound}'

# class Cat (Animal):
#     def __init__(self, name, age, weight, brade, gender, color, sound, lovkost, ohota):
#         super().__init__(name, age, weight, brade, gender, color, sound)
#         self.lovkost=lovkost
#         self.ohota=ohota
#     def showInfo(self):
#         return f' Я {self.name}. Порода: {self.brade}. Вес {self.weight}'

# class Dog (Animal):
#     def __init__(self, name, age, weight, brade, gender, color, sound, work, toy, security):
#         super().__init__(name, age, weight, brade, gender, color, sound)
#         self.work=work
#         self.toy=toy 
#         self.security=security
#     def showInfo(self):
#         return f'Я {self.name}. Я умею {self.security}'

# class Cow (Animal):
#     def __init__(self, name, age, weight, brade, gender, color, sound, produce, food):
#         super().__init__(name, age, weight, brade, gender, color, sound)
#         self.produce=produce
#         self.food=food
#     def showInfo(self):
#         return f'Я {self.name}. Я умею {self.produce} и ем {self.food}'


# cat1= Cat('kit', 3, 3, 'siyamski', 'man', 'black', 'meow', 12, 'mouse')
# dog1= Dog('Bobby', 4, 10, 'pitbul', 'man', 'gray', 'woof', 'police', 'bone', 'охранять дом')
# cow1= Cow('Daisy', 5, 80, None, 'woman', 'white', 'moo', 'давать молоко', 'траву')


# print(cow1.showInfo())
# print(dog1.showInfo())


# ------------------------------


# class Character:
#     def __init__(self, name, team, live, hp, maxHp, damage, armor, fraza):
#         self.name=name
#         self.team=team
#         self.live=live
#         self.hp=hp
#         self.maxHp=maxHp
#         self.damage=damage
#         self.armor=armor
#         self.fraza=fraza


#     def showInfo(self):
#         return f'Я {self.name}. Моя команда {self.team}. Мой статус {self.live}. Мой ХП {self.hp}. Мой урон {self.damage}. Моя броня {self.armor}. Победная фраза {self.fraza}'
    
#     def attack(self, enemy):
#         if self.team==enemy.team:
#             print('Это союзник')
#             return
        
#         if enemy.hp<=0:
#             enemy.live=False
#             enemy.hp=0
#             print (f'{enemy.name} умер')
#             return

#         if self.live==False:
#             print("Он мертв")
#             return
        
#         realDamage=self.damage*(100-enemy.armor)/100
#         enemy.hp = enemy.hp - realDamage
#         print(f'{self.name} атакует {enemy.name}. Нанес урон {self.damage}. У {enemy.name} осталось ХП:{int(enemy.hp)}')

# import random

# class Damager (Character):
#     def __init__(self, name, team, live, hp, maxHp, damage, armor, fraza, minusArmourCount):
#         super().__init__(name, team, live, hp, maxHp, damage, armor, fraza)
#         self.minusArmourCount=minusArmourCount
    
#     def getEnemyArmour(self, enemy):
#         if self.team==enemy.team:
#             return 
#         else:
#             print(f'У врага {enemy.name} по умолчанию броня {enemy.armor}.')
#             enemy.armor=enemy.armor-self.minusArmourCount
#             print(f'Теперь: {enemy.armor}.')
    
#     def attack(self, enemy):
#         if self.team==enemy.team:
#             print('Это союзник')
#             return
        
#         if enemy.hp<=0:
#             enemy.live=False
#             enemy.hp=0
#             print (f'{enemy.name} умер')
#             return

#         if self.live==False:
#             print("Он мертв")
#             return
        
        
#         dopDamage=random.randint(1, 10)
#         realDamage=(self.damage*(100-enemy.armor)/100)
#         enemy.hp = enemy.hp-(realDamage+dopDamage)
#         print(f'{self.name} атакует {enemy.name}. Нанес урон {self.damage}. У {enemy.name} осталось ХП:{int(enemy.hp)}')
    

# class Tank(Character):
#         def __init__(self, name, team, live, hp, maxHp, damage, armor, fraza):
#             super().__init__(name, team, live, hp, maxHp, damage, armor, fraza)

#         def addHp(self, ally):
#             if ally.team==self.team:
#                 print(f'У союзника {ally.name} хп {ally.hp}')
#                 if ally.hp>30:
#                     return
#                 ally.hp=ally.hp+20
#                 print(f'Теперь {ally.hp}')
#             else:
#                 print('Это не союзник.')

#         def armorMinus(self, enemy):
#             if enemy.team==self.team:
#                 print(f'Это союзник')
#                 return
#             if enemy.armor<=0:
#                 return
#             enemy.armor=enemy.armor-2
#             self.armor=self.armor+2
#             print(f'Отнял у врага 2 armor.')
#             print(enemy.armor)
#             print(self.armor)

        
# class Support(Character):
#         def __init__(self, name, team, live, hp, maxHp, damage, armor, fraza):
#             super().__init__(name, team, live, hp, maxHp, damage, armor, fraza)

        # def heal(self, ally):
        #     if ally.team!=self.team:
        #         print(f'Это враг')
        #         return
        #     if ally.live==False:
        #         print('Не жив')
        #         return
        #     print(f'У союзника {ally.name} хп {ally.hp}.')
        #     ally.hp=ally.hp+50
        #     if ally.hp>ally.maxHp:
        #         ally.hp=ally.maxHp
        #     print(f'Стало {ally.hp}.')
    
        # def makeAlive(self, ally):
        #     if ally.team!=self.team:
        #         print(f'Это не союзник')
        #         return   
        #     if ally.live!=False:
        #         print('Герой жив.')
        #         return
        #     ally.live=True
        #     print (f'Теперь герой {ally.name} жив.')
            
            


# character1= Damager('John', 'A', False, 70, 100, 20, 5, 'Hello guys', 2)
# character2= Tank('Tom', 'B', True, 80, 80, 60,  15, 'Just Text')
# character3= Support('Robert', 'A', True, 120, 120, 10, 10, 'Welcome guys')
# character4= Character('Adam', 'B', True, 20, 20, 8, 20, 'For Example')

# character3.makeAlive(character2)

# ----------------------------------

# Внешние модули - дополнительные питон файлы - для того чтобы не писать все на 1 странице и не смешивалось, каждую интернет страницу можно в отдельном окне прописывать, основная страница main всегда должна быть 
# Как импортировать из другого файла 

# import hello

# hello.just()
# hello.hi()

# -------------------------------
# но если нужно конкретизировать определенную функция из другого окна то from...import...

# from hello import just, hi

# just()
# hi()

# ---------------------------------

# import RegisterHomePageHeader
# RegisterHomePageHeader.test()
# RegisterHomePageHeader.again()

# можно переименовать файл import ... as

# import RegisterHomePageHeader as x

# x.test()
# x.again()

# from login_page.login import signIn
# signIn()

# -----------------------

# import RegisterHomePageHeader as reg
# print(reg.add(4,3))

# -----------------------

# import RegisterHomePageHeader as reg
# reg.signIn()

# -----------------------

# Есть модуль example в ней ыункция welcome('Astana') который принимает параметр, выводит этот параметр случайно от 1 до 5

# from login_page.example import welcome

# welcome('Astana')

# ----------------------- ДЗ

# from test import almaty

# almaty.welcome([12, 32, 55, 12, 100, 23, 556], 100)

# -----------------------

# def hello():
#     return('Hello guys')


# print(hello())

# Лямбда - упрощает значение функции 
# как переписать эту функцию через анонимную функцию 


# hello=lambda: "Hello guys" 

# print(hello())

# # Почему аноним? потому что hello = как переменная работает (но только это действие) а в обычную переменную нельзя пихнуть действие как:
# Но лямбда только из 1 действия состоящее, сложные функции не сделает, лучше через def

# def just(a,b):
#     return a+b

# print(just(2,4))
 
# # через ламбду

# just = lambda a,b: a+b

# print(just(2,8))

# -----------------------

# В каких случаях обязательно используют лямбду

# def again():
#     numbers =[12,344,32,56,34]
#     newNumbers=[]
#     for i in numbers:
#         res=i*2
#         newNumbers.append(res)
#     print(numbers)
#     print(newNumbers)


# again()

# МЭП

# Эту запись можно упростить через мэп, т.е: мэп запрограммирован менять значения в списке (умножать, делить, удалить и тд) и все, юольше ничего не умеет (мэп это метод списка и работает только со списком)

# numbers=[12,344,32,56,34]
# newNumbers=list(map(lambda x: x*2, numbers))

# print(numbers)
# print(newNumbers)

# -----------------------

# Но мэп не сможет сделать фильтрацию или проверку в списке! это делает фильтр!

# def again():
#     numbers =[12,344,32,56,34]
#     newNumbers=[]
#     for i in numbers:
#         if i>30:
#             newNumbers.append(i)
#     print(numbers)
#     print(newNumbers)

# again()

# Фильтр - также работает только со списком и все его функция это только пройтись по списку и выявить что то но не делать ничего из действий 

# numbers=[12,344,32,56,34]
# newNumbers=list(filter(lambda x: x>30, numbers))

# print(numbers)
# print(newNumbers)

# ----------------------- Задача

# students=[
#     {'name': 'John', 'age':20},
#     {'name': 'Alma', 'age':15},
#     {'name': 'Stan', 'age':30},
#     {'name': 'Freddy', 'age':16},
#     {'name': 'Anna', 'age':45},
#     {'name': 'Ameliya', 'age':55}
# ]

# realStudents=list(filter(lambda x:x['age']>18, students))

# for i in realStudents:
#     print(i['name'])

# ----------------------- Задача1

# students = [
#     {'name': 'John', 'age': 20, 'subjects': ['algebra', 'informatics', 'biology']},
#     {'name': 'Sam', 'age': 15, 'subjects': ['mathematics', 'biology', 'chemistry']},
#     {'name': 'Tom', 'age': 30, 'subjects': ['history', 'biology', 'informatics']},
#     {'name': 'Bob', 'age': 16, 'subjects': ['physics', 'algebra', 'mathematics']},
#     {'name': 'Adam', 'age': 45, 'subjects': ['chemistry', 'informatics', 'algebra']},
#     {'name': 'Sam', 'age': 54, 'subjects': ['history', 'mathematics', 'algebra']}
# ]


# # которые проходят информатику сохранить в новый список 

# realStudents=list(filter(lambda x:'informatics' in x['subjects'], students))

# # print(realStudents)
# for i in realStudents:
#     print(i['name'])

# -----------------------

# Git
# GitHub


# в случае потери проекта на компе, нужно сохранить в облаке, но не в обычном облаке типа гугл и тп на 5 гб, т.к они не предназначены для таких вещей, долго и плюс антивирусные проверки и тп, поэтому нужно использовать гитхаб - это сайт специальный, за секунды перекидывает в облако, тип асохраняет там, через него всегда можно вернуть и восстановить проект, а гит - это система (из которой создался гитхаб)

# -----------------------

это новый текст
















































































































































