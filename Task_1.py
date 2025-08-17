import sympy
from sympy import symbols, diff

# Визначаємо символьну змінну x
x = symbols('x')

# --- Функція 1 ---
f = x**3/3 + x**2/2 - 2*x
f_prime = diff(f, x)

print("Функція 1:")
print("Похідна:", f_prime)
print(f"Значення при x=1: {f_prime.subs(x, 1)}")
print(f"Значення при x=-1/2: {f_prime.subs(x, -1/2)}")
print("-" * 20)

# --- Функція 2 ---
g = x**2 + 1
g_prime = diff(g, x)

print("Функція 2:")
print("Похідна:", g_prime)
print(f"Значення при x=1: {g_prime.subs(x, 1)}")
print(f"Значення при x=-1/2: {g_prime.subs(x, -1/2)}")
print("-" * 20)

# --- Функція 3 ---
h = 1 / (x**2 + 1)
h_prime = diff(h, x)

print("Функція 3:")
print("Похідна:", h_prime)
print(f"Значення при x=1: {h_prime.subs(x, 1)}")
print(f"Значення при x=-1/2: {h_prime.subs(x, -1/2)}")
print("-" * 20)