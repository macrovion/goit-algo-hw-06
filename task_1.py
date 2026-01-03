import networkx as nx
import matplotlib.pyplot as plt

# створюємо граф
G = nx.Graph()

# списки станцій по лініях
red_line = [
    "Академмістечко", "Житомирська", "Святошин", "Нивки", "Берестейська",
    "Шулявська", "Політехнічний інститут", "Вокзальна", "Університет",
    "Театральна", "Хрещатик", "Арсенальна", "Дніпро", "Гідропарк",
    "Лівобережна", "Дарниця", "Чернігівська", "Лісова"
]

blue_line = [
    "Героїв Дніпра", "Мінська", "Оболонь", "Почайна", "Тараса Шевченка",
    "Контрактова площа", "Поштова площа", "Майдан Незалежності",
    "Площа Українських Героїв", "Олімпійська", "Палац 'Україна'",
    "Либідська", "Деміївська", "Голосіївська", "Васильківська",
    "Виставковий центр", "Іподром", "Теремки"
]

green_line = [
    "Сирець", "Дорогожичі", "Лук'янівська", "Золоті ворота", "Палац спорту",
    "Кловська", "Печерська", "Звіринецька", "Видубичі", "Славутич",
    "Осокорки", "Позняки", "Харківська", "Вирлиця", "Бориспільська",
    "Червоний хутір"
]

# функція для додавання ребер між станціями однієї лінії
def add_line_edges(graph, line_stations, color):
    for i in range(len(line_stations) - 1):
        graph.add_edge(line_stations[i], line_stations[i+1], color=color)
    
    # додаємо колір для вузлів
    for station in line_stations:
        graph.nodes[station]['color'] = color

# додаємо лінії до графа
add_line_edges(G, red_line, 'red')
add_line_edges(G, blue_line, 'blue')
add_line_edges(G, green_line, 'green')

# додаємо пересадки 
transfers = [
    ("Театральна", "Золоті ворота"),
    ("Хрещатик", "Майдан Незалежності"),
    ("Площа Українських Героїв", "Палац спорту")
]

G.add_edges_from(transfers, color='black') # пересадки чорним кольором

# візуалізуємо

plt.figure(figsize=(14, 10))

# визначаємо позиції вузлів
pos = nx.kamada_kawai_layout(G)

# Отримуємо кольори вузлів
node_colors = [G.nodes[n].get('color', 'grey') for n in G.nodes()]

# Отримуємо кольори ребер
edge_colors = [G[u][v].get('color', 'black') for u, v in G.edges()]

# малюємо граф
nx.draw(G, pos, 
        with_labels=True, 
        node_color=node_colors, 
        edge_color=edge_colors,
        node_size=500, 
        font_size=8, 
        font_weight='bold',
        width=2)

plt.title("Граф Київського метрополітену", fontsize=15)
plt.axis('off') 
plt.show()

# аналіз

print("--- Основні характеристики графа ---")
print(f"Кількість вершин (станцій): {G.number_of_nodes()}")
print(f"Кількість ребер (перегонів + пересадок): {G.number_of_edges()}")

print("\n--- Ступінь вершин (Топ-5 найбільш зв'язаних) ---")
# Ступінь вершини
degrees = sorted(G.degree, key=lambda x: x[1], reverse=True)

for station, degree in degrees[:6]:
    print(f"{station}: {degree}")

print("\n--- Інтерпретація ---")
print("Ступінь 1: Кінцеві станції.")
print("Ступінь 2: Звичайні проміжні станції.")
print("Ступінь 3: Вузлові станції (пересадки).")



