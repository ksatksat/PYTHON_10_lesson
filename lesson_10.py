#что выведет программа ?
def multiply(x):
    print("Привет!"*x)
multiply(100)
#что выведет программа ?
def output_msg(x = 12):
    print("Здрасти!"*x)
output_msg()
'''
Вопрос 4. Чем отличается список от кортежа?
Ответ 4. Список – изменяемый тип, а кортеж – неизменяемый тип.
'''
# найди ошибки в программе
'''
a = [привет, "мир!"]
c = a[1] + ',' + a[2]
print(c[1].upper() + c[1:])
'''
# ответы
a = ["привет", "мир!"]
c = a[0] + ',' + a[1]
print(c[0].upper() + c[1:]) # Привет,мир!


# В чем разница между прогами
# прога 1
def ret_m(x):
    y=x*x
    return y
p=ret_m(10)
# прога 2
def ret_m_2(x):
    y=x*x
p=ret_m_2(10)

'''Напишите функцию, которая будет сравнивать два числа и
возвращать наибольшее.'''
def find_greatest(a,b):
    if a>b:
        return a
    else:
        return b
print(find_greatest(10,12))#12
'''Напишите функцию, которая будет складывать строку с числом.
Можно воспользоваться функцией str().'''
def string_mult(text = "smth", num = 2):
    return text + str(num)
print(string_mult("Hello",777))#Hello777
'''Напишите функцию, которая будет фильтровать введённые
пользователем данные. Если в вводимых данных есть числа, то
данные добавляются в один список. Если чисел нет, то данные
добавляются в другой список. Вводится только один символ.
(Проверку чисел можно осуществить проверкой через сравнение
с помощью оператора not in и кортежа с набором чисел,
преобразованных в строку)'''

def defineProperListToInput(input):
    listOfInts = ['1','2','3','4','5','6','7','8','9','0']
    listOfLetters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    ints = []
    letters = []
    symbols = []
    if input in listOfInts:
        print("You entered integer")
        ints.append(int(input))
        return ints
    elif input.lower() in listOfLetters:
        print("You entered letter")
        letters.append(input)
        return letters
    else:
        print("Seems like you entered a symbol")
        symbols.append(input)
        return symbols
userInput = input("Please enter input only one char for example - 1, d, R, & : ")
result = defineProperListToInput(userInput)
print(result)
#shorter version
notInts = []
ints = []
def check(x):
    nums = ['1','2','3','4','5','6','7','8','9','0']
    if x not in nums:
        notInts.append(x)
    else:
        ints.append(int(x))
h = input("Enter input")
check(h)
'''Напишите функцию, которая будет считать периметр
правильной фигуры (Её стороны равны). Пользователь вводит
количество сторон, длину стороны, а программа выдает ответ.'''
def findPerimeter(x,y):
    result = x*y
    print(result)
print("This app finds the perimeter")
findPerimeter(int(input("Enter amount of sides")),int(input("Enter size of side")))
'''Переделайте задачу 4 так, чтобы данные о фигуре вносились в
список, а именно её периметр, количество сторон и длина.'''
figures = []
def findPerimeter_2(amountOfSides, sizeOfSide):
    perimeter = amountOfSides * sizeOfSide
    print(perimeter)
    figures.append(f"Количество сторон {amountOfSides}, Длинна {sizeOfSide}, Периметер {perimeter}")
for i in range(5):
    findPerimeter_2(int(input("Введите количество сторон")), int(input("Введите размер стороны")))
    for figure in figures:
        print(figure)
'''Напишите программу, которая считает сообщение от
пользователя и сохранит его в список, Если список вдруг
окажется кортежем (Тип данных tuple), то нужно чтобы
пользователю вывелось предупреждение, что данные не
сохранились.'''
someList = []
usersInput_2 = input("Input any message")
someList.append(usersInput_2)
if type(someList) == tuple:
    print("Data wasn't preserved!")
else:
    print("Data was saved!")
'''У Сережи дома лежит несколько игр. Список игр есть у Сережи и
его друга. Пусть если списки не совпадают, то у Сережи список
становится таким же, как у его друга.'''
list_games_sergey = ["Колобок", "Красная шапочка", "Репка"]
list_games_drug = ["Колобок", "Красная шапочка"]
if list_games_sergey != list_games_drug:
    list_games_sergey = list_games_drug[:]
print(list_games_sergey)