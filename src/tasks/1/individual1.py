# Условие индивидуального задания по варианту 12:
# Парой называется класс с двумя полями, которые обычно имеют имена first
# и second. Требуется реализовать тип данных с помощью такого класса.
# Во всех заданиях обязательно должны присутствовать: метод инициализации
# __init__; метод должен контролировать значения аргументов на корректность;
# ввод с клавиатуры read; вывод на экран display.
# Реализовать внешнюю функцию с именем make_тип(), где тип - тип
# реализуемой структуры. Функция должна получать в качестве аргументов
# значения для полей структуры и возвращать структуру требуемого типа.
# При передаче ошибочных параметров следует выводить сообщение и
# заканчивать работу.
# В раздел программы, начинающийся после инструкции
# if __name__ == '__main__', добавить код, демонстрирующий
# возможности разработанного класса.
# Поле first - дробное число, координата точки на плоскости;
# поле second - дробное число, координата точки на плоскости.
# Реализовать метод distance() - расстояние точки от начала координат.

import math


class Pair:
    def __init__(self, first, second):
        if not isinstance(first, (int, float)) or not isinstance(second, (int, float)):
            raise TypeError("Параметры должны быть числами")

        self.first = float(first)
        self.second = float(second)

    def read(self):
        while True:
            try:
                first = float(input("Введите координату first: "))
                second = float(input("Введите координату second: "))
            except ValueError:
                print("Ошибка: введите числовые координаты ещё раз.")
            else:
                self.first = first
                self.second = second
                return

    def display(self):
        print(f"first = {self.first}, second = {self.second}")

    def distance(self):
        return math.sqrt(self.first ** 2 + self.second ** 2)


def make_pair(first, second):
    return Pair(first, second)
