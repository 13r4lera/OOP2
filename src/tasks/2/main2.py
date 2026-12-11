from individual2 import Fraction

a = Fraction(1, 50)
b = Fraction(2, 25)

print("a =", end=" ")
a.display()
print("b =", end=" ")
b.display()
print("a + b =", end=" ")
(a + b).display()
print("a - b =", end=" ")
(a - b).display()
print("a * b =", end=" ")
(a * b).display()

print("a == b:", a == b)
print("a != b:", a != b)
print("a < b:", a < b)
print("a > b:", a > b)
print("a <= b:", a <= b)
print("a >= b:", a >= b)

c = Fraction()
c.read()
print("Введено:", end=" ")
c.display()
