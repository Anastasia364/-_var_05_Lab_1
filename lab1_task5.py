import math

R = float(input("Введіть R: "))
r = float(input("Введіть r: "))
H = float(input("Введіть H: "))

l = math.sqrt((R - r)**2 + H**2)  # твірна
S = math.pi * (R**2 + r**2 + (R + r) * l)

print(f"Площа повної поверхні: {S:.3f}")
