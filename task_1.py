

import pulp




model = pulp.LpProblem("Maximize_Drinks_Production", pulp.LpMaximize)


# --Змінні (кількість вироблених напоїв)--


lemonade = pulp.LpVariable("Lemonade", lowBound=0, cat='Integer')
fruit_juice = pulp.LpVariable("FruitJuice", lowBound=0, cat='Integer')


# --Функція мети: максимізувати загальну кількість продуктів--

model += lemonade + fruit_juice, "Total_Products"


# --Обмеження на ресурси--

# 1. Вода
model += 2*lemonade + 1*fruit_juice <= 100, "Water_Constraint"

# 2. Цукор
model += 1*lemonade <= 50, "Sugar_Constraint"

# 3. Лимонний сік
model += 1*lemonade <= 30, "LemonJuice_Constraint"

# 4. Фруктове пюре
model += 2*fruit_juice <= 40, "FruitPuree_Constraint"


model.solve()


print("Статус рішення:", pulp.LpStatus[model.status])
print(f"Виробництво Лимонаду: {int(lemonade.varValue)} одиниць")
print(f"Виробництво Фруктового соку: {int(fruit_juice.varValue)} одиниць")
print(f"Загальна кількість продуктів: {int(lemonade.varValue + fruit_juice.varValue)} одиниць")
