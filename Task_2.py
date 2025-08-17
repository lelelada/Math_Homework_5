import numpy as np
import matplotlib.pyplot as plt

# Визначаємо функцію та її похідну
def y(x):
    return -3 * x**2 + 30 * x

def y_prime(x):
    return -6 * x + 30

# Створюємо масив значень x
x_vals = np.linspace(-2, 12, 400)
y_vals = y(x_vals)
y_prime_vals = y_prime(x_vals)

# Знаходимо точку максимуму
x_max = 5
y_max = y(x_max)

# Візуалізація
plt.figure(figsize=(10, 6))

# Графік функції y(x)
plt.plot(x_vals, y_vals, label=r'$y = -3x^2 + 30x$', color='blue')

# Графік похідної y'(x)
plt.plot(x_vals, y_prime_vals, label=r"$y' = -6x + 30$", linestyle='--', color='red')

# Позначення точки максимуму
plt.plot(x_max, y_max, 'go', markersize=10, label=f'Точка максимуму ({x_max}, {y_max})')

# Позначення осі x=5
plt.axvline(x=x_max, color='green', linestyle=':', linewidth=1, label=r'$x=5$')

# Позначення точки перетину похідної з віссю x
plt.axhline(y=0, color='black', linewidth=0.5)
plt.axvline(x=0, color='black', linewidth=0.5)

plt.title('Візуалізація функції, її похідної та точки максимуму')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True)
plt.show()