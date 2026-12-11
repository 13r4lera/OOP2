# Условие индивидуального задания 2, вариант 12:
# Составить программу с использованием классов и объектов для решения
# задачи. Во всех заданиях, помимо указанных в задании операций, обязательно
# должны быть реализованы следующие методы: метод инициализации __init__;
# ввод с клавиатуры read; вывод на экран display.
# В раздел программы, начинающийся после инструкции
# if __name__ == '__main__', добавить код, демонстрирующий возможности
# разработанного класса.
# 12. Создать класс Fraction для работы с дробными числами. Число должно
# быть представлено двумя целочисленными полями: целая часть и дробная
# часть. Реализовать арифметические операции сложения, вычитания,
# умножения и операции сравнения.

class Fraction:
    def __init__(self, integer=0, fractional="0"):
        if not isinstance(integer, int) or isinstance(integer, bool):
            raise TypeError("Целая часть должна быть целым числом")
        if not isinstance(fractional, (int, str)) or isinstance(fractional, bool):
            raise TypeError("Дробная часть должна быть целым числом или строкой")

        text = str(fractional)
        digits = text.removeprefix("-")
        if not digits.isdigit():
            raise ValueError("Дробная часть должна содержать цифры")
        if integer > 0 and text.startswith("-"):
            raise ValueError("Знаки частей должны совпадать")

        self.integer = integer
        self.fractional = int(digits)
        if integer < 0 or text.startswith("-"):
            self.fractional = -self.fractional
        self.places = len(digits)

    def read(self):
        while True:
            try:
                integer = int(input("Целая часть: "))
                fractional = input("Дробная часть: ")
                new_value = Fraction(integer, fractional)
            except ValueError:
                print("Ошибка: некорректное число. Попробуйте ещё раз.")
            else:
                self.integer = new_value.integer
                self.fractional = new_value.fractional
                self.places = new_value.places
                return

    def display(self):
        number = self._value(self.places)
        sign = "-" if number < 0 else ""
        digits = str(abs(self.fractional)).zfill(self.places).rstrip("0") or "0"
        print(f"{sign}{abs(self.integer)},{digits}")

    def _value(self, places):
        number = self.integer * 10**self.places + self.fractional
        return number * 10 ** (places - self.places)

    def _make(self, number, places):
        result = Fraction()
        sign = -1 if number < 0 else 1
        result.integer = sign * (abs(number) // 10**places)
        result.fractional = sign * (abs(number) % 10**places)
        result.places = places
        return result

    def __add__(self, other):
        places = max(self.places, other.places)
        return self._make(self._value(places) + other._value(places), places)

    def __sub__(self, other):
        places = max(self.places, other.places)
        return self._make(self._value(places) - other._value(places), places)

    def __mul__(self, other):
        places = self.places + other.places
        return self._make(self._value(self.places) * other._value(other.places), places)

    def __eq__(self, other):
        places = max(self.places, other.places)
        return self._value(places) == other._value(places)

    def __ne__(self, other):
        return not self == other

    def __lt__(self, other):
        places = max(self.places, other.places)
        return self._value(places) < other._value(places)

    def __gt__(self, other):
        return other < self

    def __le__(self, other):
        return not self > other

    def __ge__(self, other):
        return not self < other
