from individual1 import Pair, make_pair

p1 = make_pair(3, 4)
p1.display()
print(f"Расстояние: {p1.distance()}")

p2 = Pair(0, 0)
p2.read()
p2.display()
print(f"Расстояние: {p2.distance()}")

try:
    make_pair("abc", 5)
except TypeError as error:
    print(f"Ошибка создания пары: {error}")
