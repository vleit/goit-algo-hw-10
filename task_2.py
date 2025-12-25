import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi


def f(x):
    return x ** 2

a = 0  # нижня межа
b = 2  # верхня межа


# --Побудова графіка функції--

x = np.linspace(-0.5, 2.5, 400)
y = f(x)

fig, ax = plt.subplots()
ax.plot(x, y, 'r', linewidth=2)

#Заповнення області під кривою
ix = np.linspace(a, b, 100)
iy = f(ix)
ax.fill_between(ix, iy, color='gray', alpha=0.3)

#Налаштування графіка
ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, max(y)+0.5])
ax.set_xlabel('x')
ax.set_ylabel('f(x)')
ax.axvline(x=a, color='gray', linestyle='--')
ax.axvline(x=b, color='gray', linestyle='--')
ax.set_title(f'Графік інтегрування f(x) = x^2 від {a} до {b}')
plt.grid()
plt.show()


# --Метод Монте-Карло--

N = 1_000_000  
x_rand = np.random.uniform(a, b, N)
y_rand = np.random.uniform(0, max(y), N)

#Кількість точок, що потрапили під криву
points_under_curve = np.sum(y_rand <= f(x_rand))

#Площа прямокутника
rect_area = (b - a) * max(y)

#Оцінка інтеграла методом Монте-Карло
monte_carlo_integral = rect_area * points_under_curve / N
print(f"Значення інтеграла методом Монте-Карло: {monte_carlo_integral:.6f}")


quad_result, quad_error = spi.quad(f, a, b)
print(f"Аналітичний інтеграл (quad): {quad_result:.6f}, оцінка похибки: {quad_error:e}")


error_percent = abs(monte_carlo_integral - quad_result) / quad_result * 100
print(f"Відносна похибка методу Монте-Карло: {error_percent:.4f}%")